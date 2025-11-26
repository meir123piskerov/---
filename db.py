import csv
import sqlite3

from api import app

DB = 'soldiers.db'
con = sqlite3.connect(DB)


def get_connection():
    return sqlite3.connect(DB)


def csv_upload():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("CREATE TABLE soldiers (מספר אישי,שם פרטי,שם משפחה,מין,עיר מגורים,מרחק מהבסיס)")

    with open('hayal_300_no_status.csv', 'r') as file:
        reader = csv.DictReader(file)
        load = [(i['מרחק מהבסיס'], i['עיר מגורים'], i['מין'], i['שם משפחה'], i['שם פרטי'], i['מספר אישי']) for i in
                reader]

    cur.executemany("INSERT INTO soldiers (מספר אישי,שם פרטי,שם משפחה,מין,עיר מגורים,מרחק מהבסיס) VALUES (?,?,?,?,?,?)",load)
    con.commit()
    con.close()


@app.post("/assignWithCsv")
def upload():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT * from soldiers")
    row = cur.fetchone()
    con.commit()
    con.close()
    return row


@app.get('/search/{solider_id: int}')
def get_solider(solider_id: int):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("SELECT * FROM soliders WHERE מספר אישי = ?", (solider_id,))
    row = cur.fetchone()

    conn.close()

    if row is None:
        return {"error": "Student not found"}

    return dict(row)

@app.get('/waitingList')
def waiting_list():
    con = get_connection()
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    status = "ברשימת המתנה"
    cur.execute("SELECT * FROM soliders WHERE סטטוס = ?",(status))
    row = cur.fetchone()
    con.close()
    return dict(row)
