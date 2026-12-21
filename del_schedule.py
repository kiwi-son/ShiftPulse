from db import department_db as db

def del_schedule(dept):
    coll = db[dept]
    l=[]
    for doc in coll.find():
        l.append(doc.get('shift'))

    print(l)
    for collection_name in db.list_collection_names():
        if collection_name in l:
            db.drop_collection(collection_name)