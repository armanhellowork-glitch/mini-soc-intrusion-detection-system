
import sqlite3
import time

from datetime import datetime, timedelta

from database import save_login_event, save_alert, save_port_event


DB_NAME = "soc.db"

MAX_ATTEMPTS = 5
TIME_WINDOW = 60




def detect_failed_logins(source_ip):

    # Record the failed login attempt
    save_login_event(source_ip)

    # Connect to the database
    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    # Get the number of attempts from this IP
    # within the last 60 seconds
    cutoff_time = (
        datetime.now() - timedelta(seconds=TIME_WINDOW)
    ).strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        SELECT COUNT(*)
        FROM login_events
        WHERE source_ip = ?
        AND timestamp >= ?
    """, (source_ip, cutoff_time))

    attempts = cursor.fetchone()[0]

    connection.close()

    print(f"Failed login attempts from {source_ip}: {attempts}")

    # Check whether the threshold has been reached
    if attempts >= MAX_ATTEMPTS:

        description = (
            f"{attempts} failed login attempts detected "
            f"within {TIME_WINDOW} seconds"
        )

        save_alert(
            "BRUTE_FORCE_ATTEMPT",
            source_ip,
            description
        )

        print(f"[ALERT] Possible brute-force activity from {source_ip}")



def detect_port_scan(source_ip, destination_port):

    # Save the port connection event
    save_port_event(source_ip, destination_port)

    # Connect to the database
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    # Calculate the time limit
    cutoff_time = (
        datetime.now() - timedelta(seconds=TIME_WINDOW)
    ).strftime("%Y-%m-%d %H:%M:%S")

    # Count different ports contacted by this IP
    cursor.execute("""
        SELECT COUNT(DISTINCT destination_port)
        FROM port_events
        WHERE source_ip = ?
        AND timestamp >= ?
    """, (source_ip, cutoff_time))

    port_count = cursor.fetchone()[0]

    connection.close()

    print(f"Different ports contacted by {source_ip}: {port_count}")

    # Generate an alert if 10 or more different ports are contacted
    if port_count >= 10:

        description = (
            f"{port_count} different ports contacted "
            f"within {TIME_WINDOW} seconds"
        )

        save_alert(
            "PORT_SCAN",
            source_ip,
            description
        )

        print(f"[ALERT] Possible port scan detected from {source_ip}")




if __name__ == "__main__":

    test_ip = "192.168.1.200"

    test_ports = [
        21, 22, 23, 25, 53,
        80, 110, 143, 443, 3306
    ]

    for port in test_ports:

        detect_port_scan(test_ip, port)

        time.sleep(1)
