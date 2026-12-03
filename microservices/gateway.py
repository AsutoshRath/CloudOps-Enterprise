from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse

PRODUCT_SERVICE_URL = "http://product-service:5001"


class GatewayHandler(BaseHTTPRequestHandler):

    def forward_request(self):
        path = urlparse(self.path).path

        if not path.startswith("/products"):
            self.send_json(404, {"error": "Route not found"})
            return

        body = None

        if self.command in ("POST", "PUT", "PATCH"):
            content_length = int(self.headers.get("Content-Length", 0))

            if content_length > 10000:
                self.send_json(413, {"error": "Request body too large"})
                return

            if content_length:
                body = self.rfile.read(content_length)

        target_url = PRODUCT_SERVICE_URL + self.path

        request = Request(
            target_url,
            data=body,
            method=self.command,
            headers={
                "Content-Type": self.headers.get(
                    "Content-Type", "application/json"
                )
            }
        )

        try:
            with urlopen(request, timeout=10) as response:
                response_data = response.read()
                self.send_response(response.status)
                self.send_header(
                    "Content-Type",
                    response.headers.get(
                        "Content-Type", "application/json"
                    )
                )
                self.send_header(
                    "Content-Length", str(len(response_data))
                )
                self.end_headers()
                self.wfile.write(response_data)

        except HTTPError as error:
            response_data = error.read()
            self.send_response(error.code)
            self.send_header("Content-Type", "application/json")
            self.send_header(
                "Content-Length", str(len(response_data))
            )
            self.end_headers()
            self.wfile.write(response_data)

        except (URLError, TimeoutError):
            self.send_json(502, {
                "error": "Product Service is unavailable"
            })

    def send_json(self, status, data):
        import json

        response = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):
        self.forward_request()

    def do_POST(self):
        self.forward_request()

    def do_PUT(self):
        self.forward_request()

    def do_DELETE(self):
        self.forward_request()

    def log_message(self, format, *args):
        print(f"[API Gateway] {format % args}")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5000), GatewayHandler)
    print("API Gateway running on port 5000")
    server.serve_forever()
