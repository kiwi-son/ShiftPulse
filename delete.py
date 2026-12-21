from bson.objectid import ObjectId
from db import users_db as db

id=None
Role=None
def delete(Role, id):
    coll=db[Role]
    coll.delete_one({"_id": ObjectId(id)})