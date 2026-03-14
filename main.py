import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print('no such file exists')
    except Exception as err:
        print(f'an exception occurred as {err}')

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))
    @classmethod
    def __accountgenerate(cls):
        alpha=random.choices(string.ascii_letters,k=3)
        num=random.choices(string.digits,k=3)
        spchar=random.choices('!@#$^%&*')
        id=alpha+num+spchar
        random.shuffle(id)
        return "".join(id)
    

    def Createaccount(self):
        info = {
            "name": input('tell us your name - '),
            "age": int(input("tell me your age - ")),
            "email": input("tell your email - "),
            "pin": int(input("tell pin - ")),
            "accountno": Bank.__accountgenerate(),
            "balance": 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("account has been created successfully")

            Bank.data.append(info)
            Bank.__update()

            print("please note down your account number:", info["accountno"])
    def withdrawmoney(self):
        accnumber=input("please tell your account number")
        pinn=int(input("enter pin"))
        userdata=[i for i in Bank.data if i['accountno']==accnumber and i['pin']==pinn ]
        if not userdata:
         print("sorry account not found")
         return
        else:
            amount=int(input("how much amount you want to withdrew"))
            if userdata[0]['balance'] < amount:
                print("sorry you can dont have required amount of money ")
            else:
                userdata[0]['balance']-=amount
                Bank.__update()
                print("amount withdrew successfully")
    def depositmoney(self):
        accnumber=input("please tell your account number")
        pinn=int(input("enter pin"))
        userdata=[i for i in Bank.data if i['accountno']==accnumber and i['pin']==pinn ]
        if not userdata:
         print("sorry account not found")
         return
        else:
            amount=int(input("how much amount you want to deposit"))
            if amount>10000 or amount<=0:
                print("sorry you can deposit below 10000 and above 0")
            else:
                userdata[0]['balance']+=amount
                Bank.__update()
                print("amount deposited successfully")
    def showdetail(self):
        accnumber=input("please tell your account number")
        pinn=int(input("enter pin"))
        userdata=[i for i in Bank.data if i['accountno']==accnumber and i['pin']==pinn ]
        print("your information is \n")
        for i in userdata[0]:
            print(f"{i}:{userdata[0][i]}")

    def updatedetail(self):
      accnumber=input("please tell your account number")
      pinn=int(input("enter pin"))
      userdata=[i for i in Bank.data if i['accountno']==accnumber and i['pin']==pinn ]
    
      if not userdata:
       print("sorry account not found")
       return
      else:
        user = userdata

        print("you change details")
        print("enter details for change")

        newdata = {
            "name": input('tell us your name - '),
            "email": input("tell your new email - "),
            "pin": int(input("tell new pin - ")),
        }

        if newdata['name'] == "":
            newdata['name'] = user[0]['name']

        if newdata['email'] == "":
            newdata['email'] = user[0]['email']

        if newdata['pin'] == "":
            newdata['pin'] = user[0]['pin']

        newdata['age'] = user[0]['age']
        newdata['balance'] = user[0]['balance']
        newdata['accountno'] = user[0]['accountno']

        if(type(newdata['pin']))==str:
            newdata['pin']=int(newdata['pin'])
        for i in newdata:
            if newdata[i] == userdata[0][i]:
                continue
            else:
                userdata[0][i]= newdata[i]
        Bank.__update()
        print("done successfully")

    def delete(self):
      accnumber=input("please tell your account number")
      pinn=int(input("enter pin"))
      userdata=[i for i in Bank.data if i['accountno']==accnumber and i['pin']==pinn ]
    
      if not userdata:
       print("sorry account not found")
       return
      else:
          check=input("press y if actually want otherwise n")
          if check =="n":
              print("bypassed")
          else:
              index=Bank.data.index(userdata[0])
              Bank.data.pop(index)
              print("deleted successfully")
              Bank.__update()

