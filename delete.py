from bson.objectid import ObjectId
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("Mongo_uri"))

db = client["Users"]

id=None
Role=None
def delete(Role, id):
    coll=db[Role]
    coll.delete_one({"_id": ObjectId(id)})