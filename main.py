import json
import random
import string
from pathlib import Path


class bank:
    database = 'data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database) as f:
                data = json.loads(f.read())
        else:
            print("no such file exist")
    except Exception as err:
        print(f"an exception occured as {err}")


    def create_account(self):
        info = {
            "name": input("-> Tell your name :- "),
            "age": int(input("-> Tell your age :- ")),
            "email": input("-> Tell your email id :- "),
            "pin": int(input("-> Tell your pin :- ")),
            "accountNo.": bank.__accountGenerate(),
            "balance": 0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        elif len(str(info['pin'])) != 4:
            print ("your pin must have 4 number")
        else:
            print("account has been created successfully")
            for i in info:
                print("---" * 20)
                print(f"{i} : {info[i]}")
                print("---" * 20)
            print("please note down your account number")
            bank.data.append(info)

            bank.__update()
    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(bank.data))

    @classmethod
    def __accountGenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits,k = 3)
        spchar = random.choices("!@#$%^&*", k =1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)   


    def deposit_money(self):
        accnumber = input("please tell your accound number :-")
        pin = int(input("please tell your pin :-"))

        userdata = [i for i in bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        if userdata == False:
            print("no data found")
        else:
            depMoney = int(input("-> how many money you want to deposit :- "))
            if depMoney > 10000 and depMoney < 0:
                print("the ammount is to much you can deposit below 10000")
            else:
                userdata[0]['balance'] += depMoney
                bank.__update()
                print("amount deposited successfully")





    def withdraw_money(self):
        accnumber = input("please tell your accound number :-")
        pin = int(input("please tell your pin :-"))

        userdata = [i for i in bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        if userdata == False:
            print("no data found")
        else:
            withMoney = int(input("-> how many money you want to withdraw :- "))
            if withMoney >  userdata[0]['balance'] and withMoney < 0 and withMoney > 10000:
                print("the ammount is to much you can withdraw below 10000")
            else:
                userdata[0]['balance'] -= withMoney
                bank.__update()
                print("amount withdraw successfully")


    def detail(self):
        accnumber = input("-> please tell your accound number :-")
        pin = int(input("-> please tell your pin :-"))

        userdata = [i for i in bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        if userdata == False:
            print("no data found")
        else:
            print("---" * 37)
            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}")
            print("---" * 37)

    def update_detail(self):
        accnumber = input("-> please tell your accound number :-")
        pin = int(input("-> please tell your pin :-"))

        userdata = [i for i in bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        if userdata == False:
            print("no data found")
        else:
            print("you cannot change the age, account number, balance")

            print("Fill the details for change or leave it empty if no change")

            newdata = {
                "name": input("-> please tell new name or press enter : "),
                "email":input("-> please tell your new Email or press enter to skip :"),
                "pin": input("-> enter new Pin or press enter to skip: ")
            }

            if newdata["name"] == "":
                newdata["name"] = userdata[0]['name']
            if newdata["email"] == "":
                newdata["email"] = userdata[0]['email']
            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]['pin']
            
            newdata['age'] = userdata[0]['age']

            newdata['accountNo.'] = userdata[0]['accountNo.']
            newdata['balance'] = userdata[0]['balance']
            
            if type(newdata['pin']) == str:
                newdata['pin'] = int(newdata['pin'])
            

            for i in newdata:
                 if newdata[i] == userdata[0][i]:
                     continue
                 else:
                     userdata[0][i] = newdata[i]

            bank.__update()
            print("details updated successfully")

            
    def delete_account(self):
        accnumber = input("-> please tell your accound number :-")
        pin = int(input("-> please tell your pin :-"))

        userdata = [i for i in bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        if userdata == False:
            print("no data found")
        else:
            check = input("press y if you actually want to delete the account or press n")
            if check == 'n' or check == "N":
                print("bypassed")
            else:
                index = bank.data.index(userdata[0])
                bank.data.pop(index)
                print("account deleted successfully ")
                bank.__update()


user = bank()
print ("Press 1 for creating an account")
print("Press 2 for depositing the money in the bank")
print("Press 3 for writhdrawing the money")
print("Press 4 for detail")
print("Press 5 for updating the details")
print("Press 6 for deleting your account")

check = int(input("tell your response :-"))

if check == 1:
    user.create_account()
elif check == 2:
    user.deposit_money()
elif check == 3:
    user.withdraw_money()
elif check == 4:
    user.detail()
elif check == 5:
    user.update_detail()
elif check == 6:
    user.delete_account()
else :
    print("Please tell your number bitween 1-6")