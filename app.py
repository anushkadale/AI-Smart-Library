from flask import *
import sqlite3

# ==========================
# IMPORT AI MODULES
# ==========================

try:
    from models.analytics import get_statistics
except:
    def get_statistics():
        return {
            "total_books": 0,
            "issued_books": 0,
            "available_books": 0
        }

try:
    from models.prediction import predict_reading
except:
    def predict_reading():
        return 100

try:
    from models.recommender import recommend_book
except:
    def recommend_book(title):
        return [
            "Machine Learning Basics",
            "Deep Learning Guide",
            "Data Science Handbook"
        ]

# ==========================
# FLASK APP
# ==========================

app = Flask(__name__)

# ==========================
# LOGIN PAGE
# ==========================

@app.route("/")
def login():
    return render_template("login.html")


# ==========================
# DASHBOARD
# ==========================

@app.route("/dashboard")
def dashboard():

    stats = get_statistics()

    prediction = predict_reading()

    return render_template(
        "dashboard.html",
        stats=stats,
        prediction=prediction
    )


# ==========================
# BOOK CATALOG
# ==========================

@app.route("/catalog")
def catalog():

    conn = sqlite3.connect("library.db")

    cur = conn.cursor()

    cur.execute("SELECT * FROM books")

    books = cur.fetchall()

    conn.close()

    return render_template(
        "catalog.html",
        books=books
    )


# ==========================
# BOOK DETAILS
# ==========================

@app.route("/book/<int:id>")
def book_details(id):

    conn = sqlite3.connect("library.db")

    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM books WHERE id=?",
        (id,)
    )

    book = cur.fetchone()

    conn.close()

    return render_template(
        "book_details.html",
        book=book
    )


# ==========================
# USERS
# ==========================

@app.route("/users")
def users():

    conn = sqlite3.connect("library.db")

    cur = conn.cursor()

    try:
        cur.execute("SELECT * FROM users")
        users = cur.fetchall()
    except:
        users = []

    conn.close()

    return render_template(
        "users.html",
        users=users
    )


# ==========================
# ISSUE BOOK
# ==========================

@app.route("/issue")
def issue():
    return render_template("issue_book.html")


# ==========================
# RETURN BOOK
# ==========================

@app.route("/return")
def return_book():
    return render_template("return_book.html")


# ==========================
# ANALYTICS
# ==========================

@app.route("/analytics")
def analytics():
    return render_template("analytics.html")


# ==========================
# RECOMMENDATIONS PAGE
# ==========================

@app.route("/recommendations")
def recommendations():
    return render_template(
        "recommendations.html"
    )


# ==========================
# AI RECOMMENDATION API
# ==========================

@app.route("/recommend")
def recommend():

    title = request.args.get("title")

    try:

        books = recommend_book(title)

        return jsonify(books)

    except Exception as e:

        return jsonify({
            "error": str(e)
        })


# ==========================
# CHATBOT PAGE
# ==========================

@app.route("/chatbot")
def chatbot():
    return render_template(
        "chatbot.html"
    )


# ==========================
# SEARCH BOOKS
# ==========================

@app.route("/search")
def search():

    keyword = request.args.get("q")

    conn = sqlite3.connect("library.db")

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM books
        WHERE title LIKE ?
        """,
        ('%' + keyword + '%',)
    )

    books = cur.fetchall()

    conn.close()

    return render_template(
        "catalog.html",
        books=books
    )


# ==========================
# ADD BOOK
# ==========================

@app.route(
    "/add_book",
    methods=["GET", "POST"]
)
def add_book():

    if request.method == "POST":

        title = request.form["title"]

        author = request.form["author"]

        genre = request.form["genre"]

        conn = sqlite3.connect(
            "library.db"
        )

        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO books
            (title,author,genre)
            VALUES(?,?,?)
            """,
            (title, author, genre)
        )

        conn.commit()

        conn.close()

        return redirect("/catalog")

    return render_template(
        "add_book.html"
    )


# ==========================
# DELETE BOOK
# ==========================

@app.route("/delete_book/<int:id>")
def delete_book(id):

    conn = sqlite3.connect(
        "library.db"
    )

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM books WHERE id=?",
        (id,)
    )

    conn.commit()

    conn.close()

    return redirect("/catalog")


# ==========================
# EDIT BOOK
# ==========================

@app.route(
    "/edit_book/<int:id>",
    methods=["GET", "POST"]
)
def edit_book(id):

    conn = sqlite3.connect(
        "library.db"
    )

    cur = conn.cursor()

    if request.method == "POST":

        title = request.form["title"]

        author = request.form["author"]

        genre = request.form["genre"]

        cur.execute(
            """
            UPDATE books
            SET title=?,
                author=?,
                genre=?
            WHERE id=?
            """,
            (
                title,
                author,
                genre,
                id
            )
        )

        conn.commit()

        conn.close()

        return redirect("/catalog")

    cur.execute(
        "SELECT * FROM books WHERE id=?",
        (id,)
    )

    book = cur.fetchone()

    conn.close()

    return render_template(
        "edit_book.html",
        book=book
    )


# ==========================
# RUN APP
# ==========================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )