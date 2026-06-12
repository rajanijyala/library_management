from flask import Flask, render_template_string, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import os

from models.member import StudentMember, FacultyMember

load_dotenv()

app = Flask(__name__)

uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017')
client = MongoClient(uri, serverSelectionTimeoutMS=5000)
db = client['library_db']
books_collection = db['books']

HTML = '''
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Library Management</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 0; background: linear-gradient(135deg, #f5f7ff, #e8f0ff); color: #1f2937; }
    .container { max-width: 1200px; margin: 0 auto; padding: 30px; }
    .card { background: white; border-radius: 16px; box-shadow: 0 12px 30px rgba(0,0,0,0.1); padding: 24px; margin-bottom: 20px; }
    h1, h2 { color: #2563eb; margin-top: 0; }
    .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
    form input, form button, select { width: 100%; padding: 12px; margin-top: 10px; border-radius: 8px; border: 1px solid #d1d5db; }
    form button { background: #2563eb; color: white; border: none; cursor: pointer; }
    .button-row { display: flex; gap: 10px; }
    .button-row button { flex: 1; }
    table { width: 100%; border-collapse: collapse; margin-top: 10px; }
    th, td { padding: 12px; border-bottom: 1px solid #e5e7eb; text-align: left; }
    .badge { display: inline-block; padding: 6px 10px; border-radius: 999px; background: #dcfce7; color: #166534; }
    .badge.borrowed { background: #fee2e2; color: #991b1b; }
  </style>
</head>
<body>
  <div class="container">
    <div class="card">
      <h1>Library Management</h1>
      <p>Manage books, search titles, borrow and return items, and add members from one place.</p>
    </div>

    <div class="grid">
      <div class="card">
        <h2>Add New Book</h2>
        <form method="post" action="/add">
          <input name="book_id" placeholder="Book ID" required>
          <input name="title" placeholder="Title" required>
          <input name="author" placeholder="Author" required>
          <button type="submit">Add Book</button>
        </form>
      </div>

      <div class="card">
        <h2>Search Book</h2>
        <form method="get" action="/search">
          <input name="title" placeholder="Enter title" required>
          <button type="submit">Search</button>
        </form>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <h2>Borrow / Return</h2>
        <form method="post" action="/borrow" style="margin-bottom: 10px;">
          <input name="book_id" placeholder="Book ID to Borrow" required>
          <button type="submit">Borrow</button>
        </form>
        <form method="post" action="/return">
          <input name="book_id" placeholder="Book ID to Return" required>
          <button type="submit">Return</button>
        </form>
      </div>

      <div class="card">
        <h2>Add Member</h2>
        <form method="post" action="/member">
          <input name="member_id" placeholder="Member ID" required>
          <input name="name" placeholder="Member Name" required>
          <select name="member_type">
            <option value="Student">Student</option>
            <option value="Faculty">Faculty</option>
          </select>
          <button type="submit">Add Member</button>
        </form>
      </div>
    </div>

    <div class="card">
      <h2>Book List</h2>
      <table>
        <tr><th>ID</th><th>Title</th><th>Author</th><th>Status</th></tr>
        {% for book in books %}
        <tr>
          <td>{{ book['book_id'] }}</td>
          <td>{{ book['title'] }}</td>
          <td>{{ book['author'] }}</td>
          <td><span class="badge {{ 'borrowed' if not book['available'] else '' }}">{{ 'Borrowed' if not book['available'] else 'Available' }}</span></td>
        </tr>
        {% endfor %}
      </table>
    </div>

    <div class="card">
      <h2>Members List</h2>
      <table>
        <tr><th>ID</th><th>Name</th><th>Type</th></tr>
        {% for member in members %}
        <tr>
          <td>{{ member['member_id'] }}</td>
          <td>{{ member['name'] }}</td>
          <td>{{ member['member_type'] }}</td>
        </tr>
        {% endfor %}
      </table>
    </div>
  </div>
</body>
</html>
'''


@app.route('/')
def index():
    books = list(books_collection.find())
    members_collection = db['members']
    members = list(members_collection.find())
    return render_template_string(HTML, books=books, members=members)


@app.route('/add', methods=['POST'])
def add():
    book_data = {
        'book_id': int(request.form['book_id']),
        'title': request.form['title'],
        'author': request.form['author'],
        'available': True,
    }
    books_collection.insert_one(book_data)
    return redirect(url_for('index'))


@app.route('/search')
def search():
    title = request.args.get('title', '')
    books = list(books_collection.find({'title': {'$regex': title, '$options': 'i'}}))
    members_collection = db['members']
    members = list(members_collection.find())
    return render_template_string(HTML, books=books, members=members)


@app.route('/borrow', methods=['POST'])
def borrow():
    book_id = int(request.form['book_id'])
    books_collection.update_one({'book_id': book_id, 'available': True}, {'$set': {'available': False}})
    return redirect(url_for('index'))


@app.route('/return', methods=['POST'])
def return_book():
    book_id = int(request.form['book_id'])
    books_collection.update_one({'book_id': book_id}, {'$set': {'available': True}})
    return redirect(url_for('index'))


@app.route('/member', methods=['POST'])
def member():
    member_type = request.form['member_type']
    if member_type == 'Student':
        member = StudentMember(int(request.form['member_id']), request.form['name'])
    else:
        member = FacultyMember(int(request.form['member_id']), request.form['name'])
    members_collection = db['members']
    members_collection.insert_one(member.to_dict())
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True, use_reloader=False, host='127.0.0.1', port=5000)
