from pymongo import MongoClient
from datetime import datetime, timedelta
import pytz
from schedule import send_email
import os
from dotenv import load_dotenv

load_dotenv() 
MONGO_URI = os.getenv("MONGO_URI")


# ================== TIMEZONE FIX ==================
IST = pytz.timezone('Asia/Kolkata')
now = datetime.now(IST)

start_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
end = start_day + timedelta(days=1)

dt = now  # for message
# ================== DB CONNECTION ==================
client = MongoClient(MONGO_URI)
db_shifts=client['Department']
db_schedule=client['Schedule']
db_users = client['Users']
users_sic=db_users['SIC']
users_tech=db_users['Tech']
l=[]
for name in db_shifts.list_collection_names():
    coll=db_shifts[name]
    for doc in coll.find():
        time=int(doc.get('start'))
        start_time = now.replace(hour=time, minute=0, second=0, microsecond=0)
        if now < start_time < now + timedelta(hours=8):
            data={
                "Dept": name,
                "Shift": doc.get("shift")
            }
            l.append(data)


for i in range(0, len(l)):
    sic=[]
    manpower=[]
    email=[]
    phone=[]
    shift=l[i].get("Shift")
    doc=db_schedule[shift]
    ans = doc.find_one({
        "date": {
            "$gte": start_day,
            "$lt": end
        },
        "sent": False
    })
    
    if ans is None:
        continue

    doc.update_one({"_id": ans["_id"]}, {"$set": {"sent": True}})

    manpower= ans.get('manpower') or []
    for in_charge in users_sic.find():
        if in_charge.get('Name') in manpower:
            sic.append(in_charge.get('Name'))
            email.append(in_charge.get('Email'))
            phone.append(in_charge.get('Phone'))
            manpower.remove(in_charge.get('Name'))
    for in_charge in users_sic.find():
        if in_charge.get('Name') in manpower:
            email.append(in_charge.get('Email'))
            phone.append(in_charge.get('Phone'))
        
    if len(sic) == 1:
        msg = f"""
Date: {dt.strftime('%d/%m/%Y')}
Shift: {l[i].get('Shift')}
Shift Engineer (Inst): {sic[0]}
Shift Technicians (Inst): {", ".join(manpower)}
Contact No.: 2844 / 2853 / {phone[0] if phone else 'N/A'}
"""
    else:
        msg = f"""
Date: {dt.strftime('%d/%m/%Y')}
Shift: {l[i].get('Shift')}
Shift Engineer (Inst): {", ".join(f"{name}({number})" for name, number in zip(sic, phone))}
Shift Technicians (Inst): {", ".join(manpower)}
Extn No.: 2844 / 2853
"""
    for k in range( len(email)):
           send_email(email[k], msg, l[i].get('Dept'))  
        
    
