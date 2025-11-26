import csv

import classes


def obj():
    with open("hayal_300_no_status.csv", 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        data = []
        for row in reader:
            data.append(row)
        file.close()
        return data


a = obj()
b = []
base = classes.Base()
for i in range(len(a) - 1):
    if int(a[i]['מרחק מהבסיס']) > int(a[i + 1]['מרחק מהבסיס']):
        a[i], a[i + 1] = a[i + 1], a[i]
        b.append(a[i])
for i in b:
    print(i)

