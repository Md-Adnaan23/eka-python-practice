documents = {
    "name" : "employee_handbook.pdf",
    "type": "pdf",
    "size_mb": 12,
    "status": "processed"
}
print(documents["name"])
print(documents["status"])
print(documents.get("status"))
documents["status"] = "processed"
print(documents["status"])
documents["status"] = "Done"
print(documents["status"])
documents["status"] = "ACComplished"
print(documents["status"])

print(documents.get("Length"))
for key,value in documents.items():
    print(key,":",value)

document = {
    "name": "salary_policy.pdf",
    "status": "processed",
    "metadata": {
        "pages": 20,
        "department": "Finance"
    }
}

print(document["name"])
print(document["metadata"]["pages"])
print(document["metadata"]["department"])
