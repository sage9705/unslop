"""Application entrypoint."""

from http.server import HTTPServer
from src import db
from src.routes import TaskRouteHandler


def run():
    db.init_db()
    server = HTTPServer(("localhost", 8000), TaskRouteHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()


if __name__ == "__main__":
    run()
