"""Application entrypoint wiring the database connection explicitly."""

from http.server import HTTPServer
from src import data_access
from src.routes import make_handler


def run():
    conn = data_access.create_connection(":memory:")
    handler_class = make_handler(conn)
    server = HTTPServer(("localhost", 8000), handler_class)
    print("Listening on http://localhost:8000")
    server.serve_forever()


if __name__ == "__main__":
    run()
