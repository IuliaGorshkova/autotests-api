import json

json_data = """
{
  "name": "Иван",
  "age": 30,
  "is_student": false,
  "courses": [
    "Python",
    "QA Auto",
    "API Testing"
  ],
  "address": {
    "city": "Москва",
    "zip": "10100"
  }
}
"""
parsed_data = json.loads(json_data)

print(parsed_data['name'])


data = {
     "name": "Мария",
     "age": 25,
     "is_student": True,
}
json_sring = json.dumps(data, indent=4)
print(json_sring)

with open ("json_example.json", "r", encoding="utf-8") as file:
    read_data = json.load(file)
    print (read_data)

with open ("json_user.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2, ensure_ascii=False)