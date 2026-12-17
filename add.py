
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))

db = client["Users"]
print(db.list_collection_names())

Name =None
EmpId = None
Email = None
Phone = None
Role = None

def Add (Name, EmpId, Email, Phone, Role):
    collection = db[Role]
    existing = collection.find_one({
            "$and": [
                {"EmpId": EmpId},
                {"Name": Name}
            ]
        })
    if existing:
        return True

# Insert a document

    data = {
        "Name": Name, 
        "EmpId": EmpId,
        "Email": Email,
        "Phone": Phone
    }

    collection.insert_one(data)

    print("Data inserted successfully!")

