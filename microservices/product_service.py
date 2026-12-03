from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import json
import os
import time
import psycopg
from psycopg.rows import dict_row


# Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "cloudops-postgres"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "cloudops"),
    "user": os.getenv("DB_USER", "cloudops_user"),
    "password": os.environ["DB_PASSWORD"]
}


# Establish database connection with retry
def get_connection():
    for attempt in range(10):
        try:
            return psycopg.connect(
                **DB_CONFIG,
                row_factory=dict_row
            )
        except psycopg.OperationalError:
            if attempt == 9:
                raise
            print("Database unavailable. Retrying...")
            time.sleep(3)


class ProductHandler(BaseHTTPRequestHandler):

    def send_json(self, status_code, data):
        response = json.dumps(data, default=str).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def get_product_id(self):
        path = urlparse(self.path).path
        parts = path.strip("/").split("/")

        if len(parts) != 2 or parts[0] != "products":
            return None

        try:
            product_id = int(parts[1])
            return product_id if product_id > 0 else None
        except ValueError:
            return None

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))

        if length <= 0 or length > 10000:
            raise ValueError("Invalid request body")

        data = json.loads(self.rfile.read(length))

        if not isinstance(data, dict):
            raise ValueError("JSON object expected")

        return data

    def validate_product(self, data):
        name = data.get("name")
        price = data.get("price")
        description = data.get("description")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name is required")

        if len(name) > 150:
            raise ValueError("Product name is too long")

        try:
            price = float(price)
        except (TypeError, ValueError):
            raise ValueError("Valid price is required")

        if price < 0:
            raise ValueError("Price cannot be negative")

        if description is not None and not isinstance(description, str):
            raise ValueError("Description must be text")

        return name.strip(), description, price

    # GET: Retrieve all products or one product
    def do_GET(self):
        path = urlparse(self.path).path

        try:
            with get_connection() as conn:
                with conn.cursor() as cur:

                    if path == "/products":
                        cur.execute(
                            "SELECT * FROM products ORDER BY id"
                        )
                        self.send_json(200, cur.fetchall())

                    elif path.startswith("/products/"):
                        product_id = self.get_product_id()

                        if product_id is None:
                            self.send_json(400, {
                                "error": "Invalid product ID"
                            })
                            return

                        cur.execute(
                            "SELECT * FROM products WHERE id = %s",
                            (product_id,)
                        )
                        product = cur.fetchone()

                        if product:
                            self.send_json(200, product)
                        else:
                            self.send_json(404, {
                                "error": "Product not found"
                            })

                    else:
                        self.send_json(404, {
                            "error": "Route not found"
                        })

        except psycopg.Error:
            self.send_json(500, {
                "error": "Database operation failed"
            })
        except Exception:
            self.send_json(500, {
                "error": "Internal server error"
            })

    # POST: Create a new product
    def do_POST(self):
        if urlparse(self.path).path != "/products":
            self.send_json(404, {"error": "Route not found"})
            return

        try:
            data = self.read_json()
            name, description, price = self.validate_product(data)

            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        INSERT INTO products (name, description, price)
                        VALUES (%s, %s, %s)
                        RETURNING *
                        """,
                        (name, description, price)
                    )
                    product = cur.fetchone()

            self.send_json(201, product)

        except (ValueError, TypeError, json.JSONDecodeError) as error:
            self.send_json(400, {"error": str(error)})
        except psycopg.Error:
            self.send_json(500, {
                "error": "Database operation failed"
            })
        except Exception:
            self.send_json(500, {
                "error": "Internal server error"
            })

    # PUT: Update an existing product
    def do_PUT(self):
        product_id = self.get_product_id()

        if product_id is None:
            self.send_json(400, {"error": "Invalid product ID"})
            return

        try:
            data = self.read_json()
            name, description, price = self.validate_product(data)

            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        UPDATE products
                        SET name = %s,
                            description = %s,
                            price = %s,
                            updated_at = CURRENT_TIMESTAMP
                        WHERE id = %s
                        RETURNING *
                        """,
                        (name, description, price, product_id)
                    )
                    product = cur.fetchone()

            if product:
                self.send_json(200, product)
            else:
                self.send_json(404, {"error": "Product not found"})

        except (ValueError, TypeError, json.JSONDecodeError) as error:
            self.send_json(400, {"error": str(error)})
        except psycopg.Error:
            self.send_json(500, {
                "error": "Database operation failed"
            })
        except Exception:
            self.send_json(500, {
                "error": "Internal server error"
            })

    # DELETE: Delete a product
    def do_DELETE(self):
        product_id = self.get_product_id()

        if product_id is None:
            self.send_json(400, {"error": "Invalid product ID"})
            return

        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        DELETE FROM products
                        WHERE id = %s
                        RETURNING id
                        """,
                        (product_id,)
                    )
                    deleted = cur.fetchone()

            if deleted:
                self.send_json(200, {
                    "message": "Product deleted successfully",
                    "id": product_id
                })
            else:
                self.send_json(404, {
                    "error": "Product not found"
                })

        except psycopg.Error:
            self.send_json(500, {
                "error": "Database operation failed"
            })
        except Exception:
            self.send_json(500, {
                "error": "Internal server error"
            })

    def log_message(self, format, *args):
        print(f"[Product Service] {format % args}")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5001), ProductHandler)
    print("Product Service running on port 5001")
    server.serve_forever()
