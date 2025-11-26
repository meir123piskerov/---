import sqlite3

import csv
from fastapi import FastAPI, File, UploadFile
import uvicorn
import codecs
import db
from data import obj

app = FastAPI()


@app.post("/assignWithCsv")
def upload(file: UploadFile = File(...)):
    csvReader = csv.DictReader(codecs.iterdecode(file.file, 'utf-8'))
    data = {}
    count = 1
    for rows in csvReader:
        key = count
        data[key] = rows
        count += 1

    file.file.close()
    return data


@app.get('/search/{solider_id}')
def get_solider_by_id(solider_id: int):
    obj_all = obj()
    return {"solider_id": obj_all['מספר אישי'] == solider_id}


@app.get('/waitingList')
def waiting_list():
    obj_all = obj()
    for i in obj_all:
        if i['סטטטוס'] == 'ברשימת המתנה':
            print(i)


uvicorn.run(app, host="localhost", port=5000)
