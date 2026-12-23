import pandas as pd
from datetime import datetime
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))

def get_shifts(dept):
    l=[]
    db=client["Department"]
    coll=db[dept]
    for doc in coll.find():
        l.append(doc.get("shift"))
    return l

def get_dept():
    return client['Department'].list_collection_names()

def get_schedule():
    dates = set()
    schedule={}
    db=client['Schedule']
    shifts=get_shifts("NCU-AU INST")
    for shift in shifts:
        for doc in db[shift].find():
            date = doc.get("date")
            
            date_key = date.strftime("%Y-%m-%d")
            schedule.setdefault(date_key, {})[shift] = doc.get("manpower", [])
            dates.add(date_key)
    return shifts, [{
        "date": date,
        "shifts" : schedule.get(date,{})
    }for date in sorted(dates)
    ]


def shift_storing(file, dept):
    db=client['Department'] #shifts 
    db2=client['Schedule'] # schedule according to the shift db
    shifts=get_shifts(dept)
    df=pd.read_excel(file,sheet_name=-1)
    col_num=df.shape[1]-9 # number of coloumns where shifts exist . (-9) because of want only shifts coloumn 
    dt=datetime.now()

    
    for i in shifts: 
        coll=db2[i] #according shifts db collections data are inserting into the schedule sb with same collection name of shifts 
        for j in range(1,col_num): 
            manpower=[]
            print(j,i) 

            col = df.iloc[2:, j+9] #finding shifts of a coloumn
            shift_index = col[col.str.contains(i, na=False)].index.tolist() #finding 'i' shift from that col shift then storing it's indices

            for k in shift_index: 
                manpower.append(df.iloc[k,1])

            print(manpower)

            data={
            "date": datetime(dt.year, dt.month, j),
            "manpower": manpower, #manpower is a list
            "sent": False
            }

            coll.insert_one(data) 

def schedule_exists(dept):
    db=client["Schedule"]
    existing = db.list_collection_names()
    for shift in get_shifts(dept):
        if shift in existing and db[shift].find_one():
            return True
    return False

            



