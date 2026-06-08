from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# DB create
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT,
            created_at TEXT
        )
    ''')
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')

# ADD
@app.route('/add_note', methods=['POST'])
def add_note():
    data = request.json
    note = data.get('note')

    if not note:
        return jsonify({"error": "Empty"}), 400

    time = datetime.now().strftime("%d-%m-%Y %H:%M")

    conn = sqlite3.connect('database.db')
    conn.execute('INSERT INTO notes (content, created_at) VALUES (?, ?)', (note, time))
    conn.commit()
    conn.close()

    return jsonify({"message": "Added"})

# GET
@app.route('/get_notes')
def get_notes():
    conn = sqlite3.connect('database.db')
    cursor = conn.execute('SELECT * FROM notes ORDER BY id DESC')

    notes = []
    for row in cursor:
        notes.append({
            "id": row[0],
            "content": row[1],
            "time": row[2]
        })

    conn.close()
    return jsonify(notes)

# DELETE
@app.route('/delete_note/<int:id>', methods=['DELETE'])
def delete_note(id):
    conn = sqlite3.connect('database.db')
    conn.execute('DELETE FROM notes WHERE id=?', (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Deleted"})

# EDIT
@app.route('/edit_note/<int:id>', methods=['PUT'])
def edit_note(id):
    data = request.json
    new_note = data.get('note')

    if not new_note:
        return jsonify({"error": "Empty"}), 400

    conn = sqlite3.connect('database.db')
    conn.execute('UPDATE notes SET content=? WHERE id=?', (new_note, id))
    conn.commit()
    conn.close()

    return jsonify({"message": "Updated"})

if __name__ == '__main__':
    app.run(debug=True)