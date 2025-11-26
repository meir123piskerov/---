import csv
from fastapi import FastAPI
import uvicorn

app = FastAPI()

building_a = []
for i in range(10):
    room = []
    for j in range(8):
        a = 'bed'
        room.append(a)
    building_a.append(room)
for i in building_a:
    print(i)
# @app.get('/all')
# def all_solders():
#     with open("hayal_300_no_status.csv", mode="r", encoding="utf-8") as file:
#         reader = csv.reader(file)
#         for row in reader:
#             print(row)

@app.get('/all')
def all_solders():
    with open("hayal_300_no_status.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row["מספר אישי"], row["שם פרטי"],row["שם משפחה"],row["מין"],row["עיר מגורים"],row["מרחק מהבסיס"])



uvicorn.run(app, host='localhost', port=8021)
