
import win32evtlog
import xml.etree.ElementTree as ET
import ipaddress
from detector import detect_failed_logins
import win32event
import win32con



def extract_event_fields(xml_data):

    root = ET.fromstring(xml_data)

    event_data = {}

    for data in root.findall(".//{*}EventData/{*}Data"):

        field_name = data.attrib.get("Name")
        field_value = data.text

        if field_name:
            event_data[field_name] = field_value

    return root, event_data



def process_failed_login(fields):

    source_ip = fields.get("IpAddress")
    username = fields.get("TargetUserName", "Unknown")

    if not source_ip or source_ip == "-":
        print("[!] No source IP available. Skipping.")
        return

    try:
        ipaddress.ip_address(source_ip)

    except ValueError:
        print("[!] Invalid source IP. Skipping.")
        return

    print("\n[!] Failed login event detected!")
    print("Username:", username)
    print("Source IP:", source_ip)

    print("[+] Sending failed login to detector...")

    detect_failed_logins(source_ip)



def read_security_events():

    print("[+] Mini SOC is now monitoring failed logins...")
    print("[+] Press Ctrl + C to stop monitoring.")

    query = "*[System[(EventID=4625)]]"

    signal = win32event.CreateEvent(
        None, False, False, None
    )

    subscription = win32evtlog.EvtSubscribe(
    "Security",
    win32evtlog.EvtSubscribeToFutureEvents,
    SignalEvent=signal,
    Query=query
)

    try:

        while True:

            result = win32event.WaitForSingleObject(
                signal,
                1000
            )

            if result == win32con.WAIT_OBJECT_0:

                events = win32evtlog.EvtNext(
                    subscription,
                    10,
                    1000,
                    0
                )

                for event in events:

                    xml_data = win32evtlog.EvtRender(
                        event,
                        win32evtlog.EvtRenderEventXml
                    )

                    root, fields = extract_event_fields(xml_data)
                    process_failed_login(fields)

                    

                    
    except KeyboardInterrupt:
        print("\n[+] Monitoring stopped.")

    finally:
        subscription = None
        signal = None
        print("[+] Event monitoring stopped and resources released.")

if __name__ == "__main__":
    read_security_events()
