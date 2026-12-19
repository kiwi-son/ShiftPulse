import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))

db = client["Users"]


def view():
    l=[]
    for col in db.list_collection_names():
        for doc in db[col].find():
            doc["Role"]=col
            l.append(doc)
    
    return l

