from bson.objectid import ObjectId
from db import users_db as db
from add import Add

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
    
