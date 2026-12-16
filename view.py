import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("Mongo_uri"))

db = client["Users"]


def view():
    l=[]
    for col in db.list_collection_names():
        for doc in db[col].find():
            doc["Role"]=col
            l.append(doc)

    return l

