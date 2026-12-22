import json
data = {
    "Name": "Rahul",
    "Age": 19,
    "Branch": "CSE"
}
new_entry = {
    "Name": "Geet",
    "Age": 19,
    "Branch": "CSE"
}
with open("data/students.json", "w") as file:
    json.dump([data],file,indent =4)
with open("data/students.json","r") as file:
    record = json.load(file)
record.append(data)
print(record)
with open("data/students.json", "w") as file:
    json.dump(record,file,indent =4)

