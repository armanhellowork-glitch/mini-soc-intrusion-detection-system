import sqlite3

connection = sqlite3.connect("soc.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT event_type, source_ip, description, timestamp
    FROM alerts
    ORDER BY id DESC
""")

alerts = cursor.fetchall()

print("\n===== MINI SOC SECURITY ALERTS =====")

for alert in alerts:
    print("\nEvent:", alert[0])
    print("Source IP:", alert[1])
    print("Description:", alert[2])
    print("Time:", alert[3])

connection.close()