# documents = {
#     "name" : "employee_handbook.pdf",
#     "type": "pdf",
#     "size_mb": 12,
#     "status": "processed"
# }
# print(documents["name"])
# print(documents["status"])
# print(documents.get("status"))
# documents["status"] = "processed"
# print(documents["status"])
# documents["status"] = "Done"
# print(documents["status"])
# documents["status"] = "ACComplished"
# print(documents["status"])

# print(documents.get("Length"))
# for key,value in documents.items():
#     print(key,":",value)

# document = {
#     "name": "salary_policy.pdf",
#     "status": "processed",
#     "metadata": {
#         "pages": 20,
#         "department": "Finance"
#     }
# }

# print(document["name"])
# print(document["metadata"]["pages"])
# print(document["metadata"]["department"])



# documents = [
#     {"name": "leave.pdf", "status": "processed"},
#     {"name": "salary.pdf", "status": "pending"},
#     {"name": "handbook.pdf", "status": "processed"}
# ]
# print(documents[0]["name"],documents[1]["name"],documents[1]["status"])
# print(documents[1]["name"],documents[0]["name"],documents[0]["status"])
# for document in documents:
#     if document["status"] == "processed":
#         print(document["name"])



dict = {
        "names": "MD",
        "Dept" : "cs",
        "roll" : "9"
}

# if dict["names"] == "MD":
#         print("Successfully Accessed")


# for key,value in dict.items():
#  if  key =="names" and value == "MD":
#         print("Successfully Accessed")
   


documents = [
    {"name": "leave.pdf", "status": "processed", "department": "HR"},
    {"name": "salary.pdf", "status": "processed", "department": "Finance"},
    {"name": "handbook.pdf", "status": "pending", "department": "HR"},
    {"name": "policy.pdf", "status": "processed", "department": "HR"}
]
count=0
# for doc in documents:
#     if doc["status"] == "processed" and doc["department"] == "HR":
#         count +=1;
#         print(doc["name"])
# print(count)
for doc in documents:
    if doc["name"] == "handbook.pdf" and doc["department"] == "HR":
        print(doc["status"])
