from flask import Flask, jsonify, request

from db import get_db_connection, init_db, sanitize_user_input

app = Flask(__name__)
init_db()  # creates the table and sample users if they don't exist yet


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/user")
def get_user():
    raw_username = request.args.get("username", "")

    # Validate first: bad input never reaches the database
    try:
        username = sanitize_user_input(raw_username)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    conn = get_db_connection()
    try:
        # ? placeholder = parameterized query, input is treated as data, not SQL
        row = conn.execute(
            "SELECT id, username, email, role FROM users "
            "WHERE username = ? AND status = 'ACTIVE'",
            (username,),
        ).fetchone()
    finally:
        conn.close()

    if row is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify(dict(row))


if __name__ == "__main__":
    app.run(debug=False)