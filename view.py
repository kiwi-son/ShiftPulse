from db import users_db as db



def view():
    l=[]
    for col in db.list_collection_names():
        for doc in db[col].find():
            doc["Role"]=col
            l.append(doc)
    
    return l

