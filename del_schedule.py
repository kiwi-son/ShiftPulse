import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("Mongo_uri"))

db = client["Schedule"]
db_dept= client["Department"]


def del_schedule(dept):
    dept="NCU-AU INST"
    coll = db_dept[dept]

    l=[]

    for doc in coll.find():
        l.append(doc.get('shift'))

    print(l)
    for collection_name in db.list_collection_names():
        if collection_name in l:
            db.drop_collection(collection_name)