documents =[
            "leave policy.pdf",
             "Hr_req.docs",
             "Comp_mails.pdf",
             "Admin_id.xls"
           ]
count = 0
for document in documents:

     if document.endswith(".pdf"):
           count += 1
           print(document)
print("Total Documents : ",count)
if( not documents):
      print("Empty")














documents = [
    "leave_policy.pdf",
    "employee_handbook.pdf",
    "salary_policy.docx",
    "leave_request.pdf",
    "holiday_list.pdf"
]

query = "leave"
matching_documents = []

for document in documents:

    if query in document.lower():
        matching_documents.append(document)

print(matching_documents)
print("Total matching documents:", len(matching_documents))



