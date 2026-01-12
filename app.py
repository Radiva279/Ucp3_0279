from flask import Flask, render_template, request, redirect, url_for
import sqlite3


app = Flask(__name__)
DB_NAME = "surat.db"

def connect_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connect_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS surat (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nomor_surat VARCHAR(50) NOT NULL,
        pengirim VARCHAR(100) NOT NULL,                  
        perihal VARCHAR(100) NOT NULL,
        tanggal_diterima VARCHAR(50) NOT NULL
    );''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connect_db()
    surat = conn.execute('SELECT * FROM surat').fetchall()
    conn.close()
    return render_template('index.html', surat=surat)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nomor_surat = request.form['nomor_surat']
        pengirim = request.form['pengirim']
        perihal =request.form['perihal']
        tanggal_diterima = request.form['tanggal_diterima']
        conn = connect_db()
        conn.execute('INSERT INTO surat (nomor_surat, pengirim, perihal, tanggal_diterima) VALUES (?, ?, ?, ?)', (nomor_surat, pengirim, perihal, tanggal_diterima))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connect_db()
    surat = conn.execute("SELECT * FROM surat WHERE id = ?", (id,)).fetchone()
    if not surat:
        return "Surat tidak ditemukan", 404

    if request.method == 'POST':
        nomor_surat = request.form['nomor_surat']
        pengirim = request.form['pengirim']
        perihal =request.form['perihal']
        tanggal_diterima = request.form['tanggal_diterima']
        conn.execute("UPDATE surat SET nomor_surat = ?, pengirim = ?, perihal = ?, tanggal_diterima = ?, WHERE id = ?", (nomor_surat, pengirim, perihal, tanggal_diterima, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', surat=surat)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connect_db()
    conn.execute("DELETE FROM surat WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=6001, debug=True)