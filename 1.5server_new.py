import json
from http.server import BaseHTTPRequestHandler, HTTPServer

# File paths
PREDEPARTURE_FILE = 'pre_departure.txt'
INFLIGHT_FILE = 'in_flight.txt'

# Function to read info from a text file
def read_info_file(filename):
    data = {}
    with open(filename, 'r') as file:
        for line in file:
            if ':' in line:
                key, value = line.strip().split(':', 1)
                data[key.strip()] = value.strip()
    return data

# Function to write info to a text file
def write_info_file(filename, data):
    with open(filename, 'w') as file:
        for key, value in data.items():
            file.write(f"{key}: {value}\n")

# HTTP Request Handler
class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/predeparture':
            try:
                info = read_info_file(PREDEPARTURE_FILE)
                response = json.dumps(info)
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(response.encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(f"Error: {str(e)}".encode('utf-8'))

        elif self.path == '/inflight':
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
        if self.path == '/update':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            try:
                updates = json.loads(post_data.decode('utf-8'))
                write_info_file(PREDEPARTURE_FILE, updates)
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"Pre-Departure Information Updated.")
            except Exception as e:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(f"Invalid data: {str(e)}".encode('utf-8'))

        elif self.path == '/update_inflight':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            try:
                updates = json.loads(post_data.decode('utf-8'))
                write_info_file(INFLIGHT_FILE, updates)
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
    print("✅ HTTP Server running at http://localhost:8080/")
    httpd.serve_forever()

if __name__ == '__main__':
    run()
