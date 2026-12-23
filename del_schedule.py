from db import department_db as db

def del_schedule(dept):
    coll = db[dept]
    shift_name=[]
    for doc in coll.find():
        shift_name.append(doc.get('shift'))

    for collection_name in db.list_collection_names():
        if collection_name in shift_name:
            db.drop_collection(collection_name)