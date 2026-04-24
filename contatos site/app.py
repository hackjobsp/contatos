from flask import Flask, request, jsonify, render_template, send_from_directory
import sqlite3
import os

app = Flask(__name__, static_folder='.', template_folder='.', static_url_path='')

DB_PATH = "students.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return send_from_directory('.', 'index.html')

@app.route("/api/students")
def search_students():
    query = request.args.get('q', '').strip()
    
    conn = get_db_connection()
    
    if not query:
        # Return first 20 students by default if no query
        students = conn.execute('SELECT * FROM students LIMIT 20').fetchall()
    else:
        # Search by name, period, class or parents
        search_pattern = f"%{query}%"
        students = conn.execute("""
            SELECT * FROM students 
            WHERE nome LIKE ? 
            OR filiacao1 LIKE ? 
            OR filiacao2 LIKE ? 
            OR turma LIKE ?
            OR periodo LIKE ?
        """, (search_pattern, search_pattern, search_pattern, search_pattern, search_pattern)).fetchall()
    
    conn.close()
    
    result = []
    for student in students:
        result.append(dict(student))
    
    return jsonify(result)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
