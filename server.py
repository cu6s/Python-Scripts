import json
import smtplib
from email.message import EmailMessage
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

# File paths
PREDEPARTURE_FILE = 'pre_departure.txt'
INFLIGHT_FILE = 'in_flight.txt'

# Monitoring service email config
MONITOR_EMAIL = "monitoring@eduvos.com"
ALERT_EMAIL = "alerts@eduvos.com"  # Sender email address for alert
SMTP_SERVER = "smtp.eduvos.com"
SMTP_PORT = 587  # or 465 for SSL

# Credentials would normally be securely stored or input at runtime;
# for demo, define function to prompt or load securely
ALERT_EMAIL_PASSWORD = None  # For demo, should be set securely

def send_alert_email(subject, body):
    global ALERT_EMAIL_PASSWORD
    if ALERT_EMAIL_PASSWORD is None:
        import getpass
        ALERT_EMAIL_PASSWORD = getpass.getpass(f"Enter password for {ALERT_EMAIL}: ")

    msg = EmailMessage()
    msg['From'] = ALERT_EMAIL
    msg['To'] = MONITOR_EMAIL
    msg['Subject'] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(ALERT_EMAIL, ALERT_EMAIL_PASSWORD)
            server.send_message(msg)
        print("Alert email sent successfully.")
    except Exception as e:
        print(f"Failed to send alert email: {e}")

def read_info_file(filename):
    data = {}
    with open(filename, 'r') as file:
        for line in file:
            if ':' in line:
                key, value = line.strip().split(':', 1)
                data[key.strip()] = value.strip()
    return data

def write_info_file(filename, data):
    with open(filename, 'w') as file:
        for key, value in data.items():
            file.write(f"{key}: {value}\n")

def check_safety_and_alert(data):
    alerts = []
    # Check Autopilot Status
    if data.get("Autopilot Status", "").lower() != "enabled":
        alerts.append("Autopilot Status is NOT enabled!")

    # Check Cabin Pressure
    if data.get("Cabin Pressure", "").lower() != "stable":
        alerts.append("Cabin Pressure is NOT stable!")

    # Check Wi-Fi Usage (expect format like "152MB")
    wifi_usage_str = data.get("Wi-Fi Usage", "0MB").upper().replace("MB", "").strip()
    try:
        wifi_usage = int(wifi_usage_str)
        if wifi_usage > 300:
            alerts.append(f"Wi-Fi Usage is too high: {wifi_usage}MB")
    except ValueError:
        alerts.append(f"Wi-Fi Usage value invalid: {data.get('Wi-Fi Usage')}")

    # If any alerts, send email
    if alerts:
        subject = "ALERT: In-Flight Event Safety Violation Detected"
        body = "The following safety parameters have been violated:\n\n" + "\n".join(alerts)
        print(body)  # Log on server console
        send_alert_email(subject, body)

# HTTP handler class with GET and POST endpoints
class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/inflight':
            try:
                info = read_info_file(INFLIGHT_FILE)
                response = json.dumps(info)
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(response.encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(f"Error: {str(e)}".encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'Endpoint Not Found')

    def do_POST(self):
        if self.path == '/update_inflight':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            try:
                updates = json.loads(post_data.decode('utf-8'))
                write_info_file(INFLIGHT_FILE, updates)
                # Immediately check safety and alert if needed
                check_safety_and_alert(updates)

                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"In-Flight Information Updated.")
            except Exception as e:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(f"Invalid data: {str(e)}".encode('utf-8'))

def run(server_class=HTTPServer, handler_class=RequestHandler):
    server_address = ('', 8080)
    httpd = server_class(server_address, handler_class)
    print("Server running at http://localhost:8080/")
    httpd.serve_forever()

if __name__ == '__main__':
    run()
