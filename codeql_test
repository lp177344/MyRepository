from flask import Flask, request
import sqlite3

app = Flask(__name__)


@app.route("/search")
def search():
    username = request.args.get("username", "")

    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    cursor.execute("CREATE TABLE users (username TEXT)")

    # Intentional SQL injection vulnerability
    cursor.execute(
        f"SELECT * FROM users WHERE username = '{username}'"
    )

    return str(cursor.fetchall())


if __name__ == "__main__":
    # Intentionally enabled debug mode
    app.run(debug=True)
