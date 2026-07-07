from http.server import HTTPServer, BaseHTTPRequestHandler
import time

Host = "192.168.0.220"
Port = 8080


class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Send a 200 OK response
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        # Write the response body
        message = "<h1>Hello from my server!</h1>"
        self.wfile.write(message.encode("utf-8"))

    def do_POST(self):
        # Send a 200 OK response
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        # Write the response body
        date = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        message = f'{{"message": "Hello from my server!", "date": "{date}"}}'
        self.wfile.write(message.encode("utf-8"))


# Start the server on port 8080
server = HTTPServer((Host, Port), MyHandler)
print(f"Server running on http://{Host}:{Port}")
server.serve_forever()
server.server_close()
print("Server stopped.")
