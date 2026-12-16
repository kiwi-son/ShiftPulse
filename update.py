from bson.objectid import ObjectId
import os
from dotenv import load_dotenv
from pymongo import MongoClient
from add import Add

load_dotenv()
client = MongoClient(os.getenv("Mongo_uri"))

db = client["Users"]

def update(userid, role, Name, EmpId, Email, Phone, Role):
    if role == Role:
        coll = db[role]

        duplicate = coll.find_one({
            "_id": {"$ne": ObjectId(userid)},
                "$and": [
                    {"EmpId": EmpId}, 
                    {"Name": Name}
                    ]
            })
        if duplicate:
            return False
        
        coll.update_one(
            {"_id": ObjectId(userid)},
            {"$set": {
                    "Name": Name,
                    "EmpId": EmpId,
                    "Email": Email,
                    "Phone": Phone,
                }}
            )
        return True
    value= Add(Name, EmpId, Email, Phone, Role)
    if value:
        return False
    return True
    
