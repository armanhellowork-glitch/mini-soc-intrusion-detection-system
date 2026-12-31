
from flask import Flask, render_template_string
import sqlite3

app = Flask(__name__)

DB_NAME = "soc.db"


@app.route("/")
def dashboard():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM alerts")
    total_alerts = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM alerts
        WHERE event_type = 'BRUTE_FORCE_ATTEMPT'
    """)
    brute_force_alerts = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM alerts
        WHERE event_type = 'PORT_SCAN'
    """)
    port_scan_alerts = cursor.fetchone()[0]

    cursor.execute("""
        SELECT event_type, source_ip, description, timestamp
        FROM alerts
        ORDER BY id DESC
        LIMIT 10
    """)
    recent_alerts = cursor.fetchall()

    connection.close()

    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <meta http-equiv="refresh" content="10">

        <title>Mini SOC | Security Dashboard</title>

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                padding: 30px;
                background: #0b1120;
                color: #e2e8f0;
                font-family: Arial, sans-serif;
            }

            header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 35px;
                flex-wrap: wrap;
                gap: 12px;
            }

            h1 {
                color: #38bdf8;
                margin: 0;
            }

            .status {
                color: #4ade80;
                font-size: 14px;
            }

            .subtitle {
                color: #94a3b8;
                margin-top: 8px;
            }

            h2 {
                margin-bottom: 18px;
            }

            .cards {
                display: grid;
                grid-template-columns:
                    repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 35px;
            }

            .card {
                background: #172033;
                padding: 24px;
                border-radius: 12px;
                border: 1px solid #263449;
            }

            .card h3 {
                color: #94a3b8;
                font-size: 15px;
                margin-top: 0;
            }

            .number {
                font-size: 32px;
                font-weight: bold;
                margin-bottom: 0;
            }

            .blue {
                color: #38bdf8;
            }

            .red {
                color: #f87171;
            }

            .orange {
                color: #fb923c;
            }

            .table-container {
                overflow-x: auto;
                background: #172033;
                border-radius: 12px;
                border: 1px solid #263449;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                min-width: 650px;
            }

            th, td {
                padding: 16px;
                text-align: left;
                border-bottom: 1px solid #263449;
            }

            th {
                color: #94a3b8;
                background: #1e293b;
            }

            tr:hover {
                background: #202d42;
            }

            .alert-type {
                font-weight: bold;
                color: #f87171;
            }

            .normal {
                color: #fb923c;
            }

            .empty {
                text-align: center;
                color: #94a3b8;
                padding: 25px;
            }

            footer {
                margin-top: 30px;
                color: #64748b;
                font-size: 13px;
            }
        </style>
    </head>

    <body>

        <header>
            <div>
                <h1>MINI SOC</h1>
                <p class="subtitle">
                    Security Operations Center Dashboard
                </p>
            </div>

            <div class="status">
                ● Dashboard Online
            </div>
        </header>

        <h2>Security Overview</h2>

        <section class="cards">

            <div class="card">
                <h3>Total Security Alerts</h3>
                <p class="number blue">{{ total_alerts }}</p>
            </div>

            <div class="card">
                <h3>Brute-force Alerts</h3>
                <p class="number red">{{ brute_force_alerts }}</p>
            </div>

            <div class="card">
                <h3>Port-scan Alerts</h3>
                <p class="number orange">{{ port_scan_alerts }}</p>
            </div>

        </section>

        <h2>Recent Security Events</h2>

        <div class="table-container">

            <table>
                <thead>
                    <tr>
                        <th>Event Type</th>
                        <th>Source IP</th>
                        <th>Description</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>

                <tbody>

                    {% for alert in recent_alerts %}

                    <tr>
                        <td class="alert-type">
                            {{ alert[0] }}
                        </td>

                        <td>{{ alert[1] }}</td>

                        <td>{{ alert[2] }}</td>

                        <td>{{ alert[3] }}</td>
                    </tr>

                    {% else %}

                    <tr>
                        <td colspan="4" class="empty">
                            No security alerts found.
                        </td>
                    </tr>

                    {% endfor %}

                </tbody>
            </table>

        </div>

        <footer>
            Mini SOC Intrusion Detection System |
            Built with Python, Flask and SQLite
        </footer>

    </body>
    </html>
    """,
    total_alerts=total_alerts,
    brute_force_alerts=brute_force_alerts,
    port_scan_alerts=port_scan_alerts,
    recent_alerts=recent_alerts)


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
