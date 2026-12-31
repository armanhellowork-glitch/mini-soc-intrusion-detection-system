
import sqlite3
from datetime import datetime, timedelta

DB_NAME = "soc.db"


def create_database():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            source_ip TEXT NOT NULL,
            description TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS login_events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source_ip TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
""")

    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS port_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_ip TEXT NOT NULL,
            destination_port INTEGER NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)


    connection.commit()
    connection.close()



def save_login_event(source_ip):

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        """
        INSERT INTO login_events (source_ip, timestamp)
        VALUES (?, ?)
        """,
        (source_ip, timestamp)
    )

    connection.commit()
    connection.close()





def save_alert(event_type, source_ip, description):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cutoff_time = (
        datetime.now() - timedelta(seconds=60)
    ).strftime("%Y-%m-%d %H:%M:%S")

    # Check whether the same alert already exists
    # for this IP within the last 60 seconds
    cursor.execute("""
        SELECT COUNT(*)
        FROM alerts
        WHERE event_type = ?
        AND source_ip = ?
        AND timestamp >= ?
    """, (event_type, source_ip, cutoff_time))

    existing_alert = cursor.fetchone()[0]

    if existing_alert == 0:

        cursor.execute("""
            INSERT INTO alerts
            (event_type, source_ip, description, timestamp)
            VALUES (?, ?, ?, ?)
        """, (event_type, source_ip, description, timestamp))

        connection.commit()

        print("[+] New security alert saved!")

    else:
        print("[!] Duplicate alert ignored.")

    connection.close()




def save_port_event(source_ip, destination_port):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO port_events
        (source_ip, destination_port, timestamp)
        VALUES (?, ?, ?)
    """, (source_ip, destination_port, timestamp))

    connection.commit()
    connection.close()

    print(f"[+] Port event saved: {source_ip} -> {destination_port}")



if __name__ == "__main__":

    create_database()

    save_alert(
        "FAILED_LOGIN",
        "192.168.1.10",
        "Multiple failed login attempts detected"
    )

    print("Database created and test alert saved successfully!")