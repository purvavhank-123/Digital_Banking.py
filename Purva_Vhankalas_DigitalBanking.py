from colorama import Fore,init
from time import sleep
from rich.progress import track
import datetime
import qrcode
import random
import json
import os
import cv2
import time
import sys

init(autoreset=True)

Categories = ["Food", "Travel", "Bill", "Shopping", "Education", "Health", "Other"]

Safe_Place = ["Saving Account","Current Account","Student Account","Salary Account","Premium Account"]

OTP = ['1','2','3','4','5','6','7','8','9','0']

names = ["Rajesh Kumar","Suraj Sharma","Anil Verma","Neha Singh","Rohit Patil","Kiran Joshi","Sandeep Yadav",
"Meena Iyer","Arjun Nair","Kavita Deshmukh"]

data = {
    "Accounts" : {

    }
}

def timestamp():
    """Return Present time with day, Month and Year"""
    x = datetime.datetime.now()
    time = x.strftime("%X"+" %p"+" - %a"+" %d"+" %b"+" %Y")
    return time


def Show_Loading(load = "Processing data"):
    """Loading To Open Required Choice"""    
    def process_data():
        sleep(0.05)

    for _ in track(range(100), description=f'[green]{load}'):
        process_data()
    

def LoadingTime(load = '⏳ Processing',status = 1):
    """Shows Loading To Open Required Choice"""
    time.sleep(1)
    print(Fore.LIGHTWHITE_EX + f'\n{load} ',end= "",flush=1)
    time.sleep(1)
    print(Fore.LIGHTWHITE_EX + '.',end= "",flush=1)
    time.sleep(1)
    print(Fore.LIGHTWHITE_EX + '.',end= "",flush=1)
    time.sleep(1)
    print(Fore.LIGHTWHITE_EX + '.',end= "",flush=1)
    time.sleep(1)
    if status == 0:
        print(Fore.LIGHTWHITE_EX +  ' ❌')
        return

    print(Fore.LIGHTWHITE_EX +  ' ✓')


def StoreErrors(Username,e,Sources):
    """Store Errors In log file"""   
    with open("Errors.log",'a',newline='\n') as f:
        f.write(f'\n{Username},{e},{Sources},{timestamp()}')


def BlockAccount(Username):
    """Block Account After 3 fail trails of PIN"""
    with open('Data.json','r+') as f:
        data = 0
        file = json.load(f)
        for i,j in file["Accounts"].items():                        
            if i==Username:
                data = j
                file['Accounts'].pop(i)
                file["Accounts"]['BLOCK'+Username] = data
                f.seek(0)
                json.dump(file, f, indent=4)
                f.truncate()
                exit() 


def AccountType():
    """Display Account Types"""
    try:
        print(Fore.LIGHTWHITE_EX + "\nTypes Of Account :- \n")
        idx = 1
        for i in Safe_Place:
            print(Fore.WHITE + str(idx)+' . ' + i)
            idx += 1
        
        Type = int(input("\n👉 Select Account Type Option: "))
        if (Type < 6 and Type > 0):
            print(Fore.LIGHTYELLOW_EX + "\nAccount Type : "+Safe_Place[Type-1])
            return Safe_Place[Type-1]
        else:
            print(Fore.LIGHTRED_EX + "\nEnter Correct Option ! Try Again !!")
            return AccountType()
    
    except Exception as e:
        print(Fore.LIGHTRED_EX + "\nEnter Correct Option , Nothing Else !")
        return AccountType()
            

def ProgramRunOrNot():
    """Checking Python Version Is Egligible Or Not To Run This Code"""
    if sys.version_info < (3,8):
        return 0
    else:
        return 1


def GetBirthDate():
    """Check Entered Birthdate IS Correct Or Not and Return"""
    try: 
        BirthDate = input(Fore.LIGHTMAGENTA_EX + "\nEnter your birthday in dd/mm/yyyy format : ")
        if(len(BirthDate) != 10):
            print(Fore.LIGHTRED_EX + "\n⚠  Enter Correct Birthdate")
            return GetBirthDate()

        if (BirthDate[2]+BirthDate[5]) != "//" :
            print(Fore.LIGHTRED_EX + "\n⚠  Enter Birthdate In Given Format !")
            return GetBirthDate()

        elif (BirthDate[0:2]+BirthDate[3:5]+BirthDate[6:]).isdecimal() == 0:
            print(Fore.LIGHTRED_EX + "\n⚠  Enter Proper Digits In Birthdate Nothing Else !")
            return GetBirthDate()

        elif(int(BirthDate[0:2]) > 31 or int(BirthDate[3:5]) > 12):
            print(Fore.LIGHTRED_EX + "\n⚠  Enter Proper Digits In Birthdate Nothing Else !")
            return GetBirthDate()

        elif(2026 - int(BirthDate[6:]) < 18):
            print(Fore.LIGHTRED_EX + "\n⚠  You Must at least 18 years Old , Sorry! You are not eligible for Net Banking.")
            return 0

        return BirthDate

    except Exception as e:
        print(Fore.LIGHTRED_EX + "\n⚠  Enter Correct Birthdate")
        return GetBirthDate()


def GeneratePIN(Username,use = 1):
    """Generate 4-digit PIN for safe transaction"""
    try:
        if use == 1:
          print(Fore.LIGHTYELLOW_EX + "\n📌 Security PIN Contains Only 4 Digit")

        GeneratePin = input(Fore.LIGHTYELLOW_EX + "\nGenerate Security PIN (4-digit) : ")
        if(len(GeneratePin) != 4):
            print(Fore.LIGHTRED_EX + "\n⚠ Enter Only 4 digits Not Anything Else!")
            return GeneratePIN(Username)
         
        return int(GeneratePin)
    
    except Exception as e:
        print(Fore.LIGHTRED_EX + "\n⚠ Enter Only 4 digits Not Anything Else!")
        StoreErrors(Username,e,"Invalid PIN Entered")
        return GeneratePIN(Username)
    
    
def MobileNumber(Username):
    """Check Entered Mobile No. Is Correct Or Not"""
    try:
        PhoneNo = input(Fore.WHITE + "\nEnter Mobile No. : ")
        if(len(PhoneNo) != 10):
            print(Fore.LIGHTRED_EX + "\n⚠ Mobile number Should Contain 10 Digits!")
            return MobileNumber(Username)
        return int(PhoneNo)

    except Exception as e :
        print(Fore.LIGHTRED_EX + "\n⚠ Mobile number Should Contain Only Digits Nothing Else!")
        StoreErrors(Username,e,"Invalid Mobile Number Entered")
        return MobileNumber(Username)


def SelectCategory():
    """Display Various Categories like Food,Travel etc"""
    count= 0    
    print(Fore.WHITE + "\nCategories :- \n")
    for i in Categories:
        count += 1
        print(Fore.WHITE + str(count)+".",Fore.WHITE + i,end="   ")
    
    print('\n')
    item = input(Fore.WHITE + "Enter Category Name For Which You Have To Add Money / Transfer / Withdraw : ")
    if item.capitalize() in Categories:
        return item.capitalize()

    print(Fore.LIGHTYELLOW_EX + "\nEntered Element Is Not In Given Categories It is Considered as Other")
    return 'Other'


def GetDataInProper(Data,count = 1):
    """Display Dictionary Data In Proper Steps"""   
    print('\n' + Fore.WHITE + str(count)+'.',end = " ")
    for i,j in Data.items():
        if i == 'id':
            if 0<count<10:
                print(Fore.WHITE + f'{i:<14}:    {j}')
                continue
            else :
                print(Fore.WHITE + f'{i:<12} :    {j}')
                continue

        print(Fore.WHITE + f'{i:<17}:    {j}')    

    print(90*'-')


def CheckAccountLimit(Type,Bal,Transfer):
    """Check Maximum Limit Of Transfer and Balance In Account""" 
    if Type == Safe_Place[0]:
        if Bal > 1000000 :
            return 1
        if Transfer > 100000 :
            return 1
        
    elif Type == Safe_Place[1]:        
        if Transfer > 1000000 :
            return 1       

    elif Type == Safe_Place[2]:
        if Bal > 10000 :
            return 1
        if Transfer > 1 :
            return 1

    elif Type == Safe_Place[3]:
        if Bal > 200000 :
            return 1
        if Transfer > 1 :
            return 1

    elif Type == Safe_Place[4]:
        if Bal > 10000000 :
            return 1
        if Transfer > 2500000 :
            return 1
    
    return 0


def AppendTransactions(Username,Amount,mode,category,note = 'none',counterparty = "self"):
    """Store Transactions Done by User"""   
    try:
        count = 1
        with open('Data.json') as f:        
            file_load = json.load(f)
            count = len(file_load["Accounts"][Username]["Transactions"])

        Record = {
            "id"           : Username[:4]+f'_{count+1}',
            "timestamp"    : timestamp(),
            "type"         : mode,
            "amount"       : Amount,
            "note"         : note,
            "category"     : category,
            "counterparty" : counterparty
        }         

        with open('Data.json','r+') as f:        
            file_load = json.load(f)
            file_load["Accounts"][Username]["Transactions"].append(Record)           

            Bal = file_load["Accounts"][Username]["Balance"]
            if mode == "Deposit":
                if CheckAccountLimit(file_load["Accounts"][Username]["Account_Type"],int(Bal) + int(Record["amount"]),0):
                    print(Fore.LIGHTRED_EX + "\n⚠ Amount exceeds your account limit !")
                    return 0
                
                file_load["Accounts"][Username]["Balance"] = int(Bal) + int(Record["amount"])                             

            else :
                if int(Bal) - int(Record["amount"]) < 0 :
                    print(Fore.LIGHTRED_EX + "\n⚠ Insufficient Balance")
                    return 0
                
                if CheckAccountLimit(file_load["Accounts"][Username]["Account_Type"],0,Amount):
                    LoadingTime('⏳ Processing',0)
                    print(Fore.LIGHTRED_EX + "\n⚠  Amount exceed your daily transfer limit !")
                    return 0

                file_load["Accounts"][Username]["Balance"] = int(Bal) - int(Record["amount"])                               

            f.seek(0)                  
            json.dump(file_load, f, indent=4)  
            f.truncate()
            return 1                   

    except Exception as e:
        print("Unable To Record Transaction")
        StoreErrors(Username,e,"Record Transactions")
        return 0


def WelcomeScreen():
    """Welcome Board Which Introduce Application"""
    Welcome = """\n*───────────────────────────────────────────────────────────────────*
* ┌───────────────────────────────────────────────────────────────┐ *
* │                WELCOME IN DIGITAL WALLET                      │ *
* │                                                               │ *
* │       MAKE TRANSACTION SECURELY 💵 ! SAVE YOUR TIME ⌛ !!     │ *
* │                                                               │ *
* └───────────────────────────────────────────────────────────────┘ *
*───────────────────────────────────────────────────────────────────*"""
    print(Fore.LIGHTGREEN_EX + Welcome)


def CreateLogin():
    """Select Options For Create / login Account Or If User Want To Exit Then Enter Simply 0"""
    OpenAccount = """\n┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                      ┃
┃   ✨ Select Option 👇                ┃
┃                                      ┃
┃     1. Create Account                ┃
┃                                      ┃
┃     2. Login                         ┃
┃                                      ┃
┃     0. Exit                          ┃
┃                                      ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"""

    print(Fore.LIGHTGREEN_EX + OpenAccount)


def MenuUser():
    """This Gives Various Way To Add/Withdraw Money And Update User Profile"""
    menu = """\n╭────────────────────────────────────────────────────────────────────────────────────────╮
│                                                                                        │
│                                🏦  DIGITAL WALLET                                      │
│                                                                                        │
│       1. Add Money (Deposit)                        7. Transaction History             │
│                                                                                        │
│       2. Withdraw Money                             8. Report: Spend by Category       │
│                                                                                        │
│       3. Show Balance                               9. Report: Monthly In/Out          │
│                                                                                        │
│       4. Transfer (UPI)                             10. Report: Top Payees             │
│                                                                                        │
│       5. Generate QR to Receive Payment             11. Change PIN                     │
│                                                                                        │
│       6. Pay via QR (scan/paste payload)            0. Logout                          │
│                                                                                        │
╰────────────────────────────────────────────────────────────────────────────────────────╯"""

    print(Fore.LIGHTMAGENTA_EX + menu)

    
def VerifyOTP(Username):
    """Send OTP To Verify Entered Mobile No. Is Of User Or Not"""
    try:    
        LoadingTime('Verifying Your Mobile Number')
        otp = random.choice(OTP)+random.choice(OTP)+random.choice(OTP)+random.choice(OTP)
        print("\nOTP (One Time Password) :",otp)

        Getotp = input('\nEnter OTP : ')
        if Getotp == otp :
            time.sleep(0.2)
            print(Fore.LIGHTWHITE_EX + 'Verified',end = " ")
            time.sleep(0.1)
            print(Fore.LIGHTWHITE_EX + '✔')
        else :
            print(Fore.LIGHTRED_EX + '\nWrong OTP !')
            input(Fore.LIGHTBLACK_EX + '\nPress Enter to To resend OTP ... ')
            return VerifyOTP(Username)

    except Exception as e:
        print(Fore.LIGHTRED_EX + 'Something is Wrong ! Try Again !!')
        StoreErrors(Username,e,'Send OTP')


def CheckUsername(trial = 0):
    """Checking Entered Username Is Correct Or Not"""
    try:    
        UserName = input(Fore.LIGHTCYAN_EX + "\nEnter UserName : ")    
        with open('Data.json') as f:
            file = json.load(f)
        
        for i in file["Accounts"]:  
            if i == UserName :    
             return UserName
            
        trial += 1
        if trial == 2:
            print(Fore.LIGHTRED_EX + '\nOnly 1 Chance is Available !') 
            return CheckUsername(trial) 

        elif trial == 3:
            print(Fore.LIGHTRED_EX + '\n❌ You Exceed Your Limit !')
           
        
        print(Fore.LIGHTRED_EX + "\n⚠  Invalid Username")
        return CheckUsername(trial)
    
    except Exception as e:
        trail += 1
        if trial == 2:
            print(Fore.LIGHTRED_EX + '\nOnly 1 Chance is Available !')            
            return CheckUsername(trial)
        
        elif trial == 3:
            print(Fore.LIGHTRED_EX + '\n❌ You Exceed Your Limit !')
                    
        StoreErrors(Username,e,"Checking Username")
        print(Fore.LIGHTRED_EX + '❌ Something is wrong ! Try Again !!')
        return CheckUsername(trial)


def CheckPIN(Username,trial = 0):
    """Checking Entered PIN Is Correct Or Not"""   
    try:           
        GenPIN = int(input(Fore.LIGHTCYAN_EX + "\nEnter PIN : "))
        with open('Data.json') as f:
            file = json.load(f)

        for i,j in file["Accounts"].items():
            if i == Username:
                if(GenPIN == j['PIN']):
                    return GenPIN
                else:
                    trial += 1
                    if trial == 2:
                        print(Fore.LIGHTRED_EX + '\nOnly 1 Chance is Available !')
                        return CheckPIN(Username,trial)
                                    
                    elif trial == 3:
                        print(Fore.LIGHTRED_EX + '\n❌ You Exceed Your Limit !')
                        print(Fore.LIGHTRED_EX + 'Kindly , Contact With Your Bank Manager!')
                        BlockAccount(Username)
                    
                    print(Fore.LIGHTRED_EX + "\n⚠  Invalid PIN")
                    return CheckPIN(Username,trial)
                
    except Exception as e:       
        trial += 1
        if trial == 2:
            print(Fore.LIGHTRED_EX + "Only 1 Chance is available !")
            return CheckPIN(Username,trial)
        
        if trial == 3:
            print(Fore.LIGHTRED_EX + '❌ You Exceed Your Limit!')
            print(Fore.LIGHTRED_EX + 'Kindly , Contact With Your Bank Manager!')
            BlockAccount(Username)
        
        print(Fore.LIGHTRED_EX + "\n⚠  Invalid PIN")
        StoreErrors(Username,e,"Checking PIN")
        return CheckPIN(Username,trial)
    

def CheckAmount(Money):
    """Check Valid Number Is Entered By User Or Not"""
    try:
        Money = int(Money)
        if Money <= 0:
            print(Fore.LIGHTRED_EX + "\nPlease Enter Valid Amount!")
            return 1
                
        return 0
      
    except ValueError:
        print(Fore.LIGHTRED_EX + "\nEnter Only Amount Nothing Else!")
        return 1
    

def SCAN_QR(Username):
    """Scan QR Present In file To Transfer Money"""
    try:
        detector = cv2.QRCodeDetector()

        def process_payment(qr_data):       
            LoadingTime(Fore.LIGHTBLACK_EX + 'Scanning QR')
            pay_to = random.choice(names)
            print(Fore.WHITE + f"\nPayment Receiver: {pay_to}")
            amount = input(Fore.WHITE + "\nEnter the payment amount: ")
            if CheckAmount(amount) :
                return
            
            amount = int(amount)                
            item = SelectCategory()
            note = input('\nWrite Note If Want : ')
            CheckPIN(Username)     
            payment_status = AppendTransactions(Username,amount,'Transfer Amount Through QR Scan',item,note,pay_to)
            if payment_status == 0:
                return
                            
            LoadingTime('⏳ Transferring')
            print(Fore.LIGHTYELLOW_EX + f"\n🎉 Payment Transfered successfully ✓")
            return

        def scan_qr_from_image(image_path):
            if not os.path.exists(image_path):
                print("\nError: File does not exist.")
                return 
            img = cv2.imread(image_path)
            if img is None:
                print("\nError: Could not load image.")
                return 
            data, bbox, _ = detector.detectAndDecode(img)
            if data:
                if process_payment(data) == 0:
                   return 
                
                return
            else:
                print("No QR found in image.")
                return

        image_path = input("\nEnter path of the image file containing QR: ")
        if image_path.startswith('"'):
            image_path = image_path[1:len(image_path)-1]

        scan_qr_from_image(image_path)

    except Exception as e:
        StoreErrors(Username,e,'Transfer Money Through QR')

  
def Transfer(Username):
    """Transfer Money Through Mobile No. Or QR Scan"""
    try :
        print(Fore.LIGHTWHITE_EX + ' Transfer Money Safely '.center(90,'='))
                    
        print(Fore.CYAN + "\n1.Mobile Number")
        print(Fore.CYAN + "2.Scan QR")                  
        choose = input(Fore.LIGHTWHITE_EX + "\nEnter Choice(1 or 2) : ")

        if(choose == '1'):            
            PhoneNo = MobileNumber(Username)
            receiver = random.choice(names)
            print(Fore.RESET + '\nPayment Receiver :',receiver)
            print("Mobile No. :",PhoneNo)
            Amount  = input(Fore.LIGHTGREEN_EX + "\nEnter Amount : ")
            if CheckAmount(Amount) :
                return 0
            
            Amount = int(Amount)
            item = SelectCategory()
            note = input('\nWrite Note If Want : ')
            CheckPIN(Username)
            PaymentStatus = AppendTransactions(Username,Amount,'Transfer Through Mobile no.',item,note,receiver)
            if PaymentStatus == 0: 
                return
            LoadingTime('⏳ Transferring')
            print(Fore.LIGHTYELLOW_EX + f"\n🎉 Payment Transfered successfully ✓")
            return

        elif(choose == '2'):
            SCAN_QR(Username)
        
        else:
            print(Fore.LIGHTRED_EX + "\nEnter Correct Number (1 or 2)")
                
    except Exception as e :
        StoreErrors(Username,e,"Transfer Money")
        return 0
    

def MainProcess(Username):
    """Execute All Processes After Entering Correct Choice like 
    Transfer / Add / Withdraw Money, Also Update Profile"""
    while(1):
        MenuUser()
        choose = input(Fore.LIGHTWHITE_EX + "\n👉  Choose The Option (0-11) : ")
        if(choose == '1'): 
            try : 
                print('\n',Fore.LIGHTGREEN_EX + " ADD AMOUNT ".center(90,'='))
                Money = input(Fore.LIGHTWHITE_EX + "\nEnter Amount : ")
                if CheckAmount(Money) :
                    continue
                
                Money = int(Money)
                item = SelectCategory()               
                note = input('\nWrite Note If Want : ')
                CheckPIN(Username)
                input(Fore.LIGHTBLACK_EX + "\nPress Enter To Add Amount ...")                
                AppendTransactions(Username,Money,"Deposit",item,note)
                LoadingTime()
                print(Fore.LIGHTGREEN_EX + "\n🎉 Your Money Is Added In Your Account Successfully !\n")
                print(Fore.LIGHTWHITE_EX + ' THANK YOU '.center(90,'='))

            except Exception as e:
                print(Fore.LIGHTRED_EX + 'Enter Only Amount Nothing Else !')
                StoreErrors(Username,e,'Add Money In Account')


        elif(choose == '2'):
            try:
                print('\n',Fore.WHITE + ' Withdraw Money '.center(89,'='))
                Withdraw = input(Fore.WHITE + "\nEnter Withdraw Amount : ")
                if CheckAmount(Withdraw) :
                    continue
                
                Withdraw = int(Withdraw)
                item = SelectCategory()
                note = input('\nWrite Note If Want : ')
                input(Fore.LIGHTBLACK_EX + "\nPress Enter to Withdraw Your Amount ...")
                CheckPIN(Username)                
                if AppendTransactions(Username,Withdraw,"Withdraw",item,note) == 0:
                    continue         
                LoadingTime('⏳ Collecting')               
                
                print(Fore.LIGHTGREEN_EX + '\n🎉 Your Required Amount Withdraw Successfully !\n')
                
                print(Fore.LIGHTWHITE_EX + ' Collect Your Amount 💵 ! Thank You !! '.center(88,'-'))
              
            except Exception as e:
                print(Fore.LIGHTRED_EX + "⚠ Enter Only Amount Nothing Else !")                
                StoreErrors(Username,e,'Withdraw Money')
            

        elif(choose == '3'):
            try:
                print('\n',Fore.LIGHTGREEN_EX + " Account Balance ".center(89,'-'),'\n')
                with open('Data.json') as f:
                    file = json.load(f)
                    Bal = file['Accounts'][Username]['Balance']
                    Show_Loading('Fetching Balance')                
                    print(Fore.LIGHTGREEN_EX + "\n\nYour Balance : ",Bal,'\n')

            except Exception as e:
                print(Fore.LIGHTRED_EX + 'Something is wrong ! Try Again !!')
                StoreErrors(Username,e,'Check Balance')           
            

        elif(choose == '4'):
            Transfer(Username)            

        elif(choose == '5'): 
            try:
                print(Fore.WHITE + " Generate Your QR CODE ".center(90,'='))
                input(Fore.LIGHTBLACK_EX + "\nPress Enter to Generate QR CODE ...")
                LoadingTime('⏳ Generating QR')            
                data = 'QR Code using make() function'
                img = qrcode.make(data)
                img.save('MyQRCode.png')
                print(Fore.WHITE + "\n🎉 Your QR CODE Is Generated Successfully !")
                print(Fore.YELLOW + f"\nYour QR CODE Is Stored In File {'MyQRCode.png'}")

            except Exception as e:
                print(Fore.LIGHTRED_EX + '\nSomething is wrong ! Try Again !!')
                StoreErrors(Username,e,'Generate QR Code')
            

        elif(choose == '6'):
            print('\n'+Fore.LIGHTYELLOW_EX + ' Transfer Money Through QR Safely '.center(90,'='))
            SCAN_QR(Username)           
            
        elif(choose == '7'):
            try:      
                print('\n',Fore.LIGHTWHITE_EX + ' Transactions History '.center(90,'-'),'\n')
                Show_Loading('Collecting Records')

                with open('Data.json') as f:
                    file = json.load(f)

                for i,j in file["Accounts"].items():
                    if(i == Username):
                        count = 0
                        History = j['Transactions']
                        for k in History:
                            count += 1
                            GetDataInProper(k,count)
            
            except Exception as e:
                print(Fore.LIGHTRED_EX + '\nSomething is wrong ! Try Again !!')
                StoreErrors(Username,e,'Check Transaction History')

        elif(choose == '8'):
            print('\n',Fore.YELLOW + " Category Wise Report ".center(89,'=')) 
            try:
                Category = input(Fore.LIGHTWHITE_EX + "\nEnter Category Name: ")
                if Category == "" :
                    Category = "Other"

                LoadingTime('⏳ Fetching Data')              
                with open('Data.json') as f:
                    file = json.load(f)
                    
                    for i,j in file["Accounts"].items():
                        if i==Username:
                            count = 0
                            Data = j["Transactions"]
                            ItemPresent = 0
                            for k in Data:                                
                                if k["category"] == Category.capitalize():
                                    ItemPresent = 1
                                    count += 1
                                    GetDataInProper(k,count)

                            if ItemPresent == 0:
                                print(Fore.LIGHTRED_EX + "\nNo Such Category Is Present In Your Records")

                        
            except Exception as e:
                StoreErrors(Username,e,'Category Wise Report')

           
        elif(choose == '9'): 
            print('\n',Fore.LIGHTWHITE_EX + " Summary Of Monthly In And Out ".center(89,'='))      
          
            InFlowAmount = dict()
            OutFlowAmount = dict()
            try:
                LoadingTime('⏳ Preparing Summary')
                print(Fore.LIGHTGREEN_EX + f'\nMonth (YYYY-MM)   |     In Amount Total     |    Out Amount Total    |')
                print(Fore.LIGHTGREEN_EX + f'{70*'-'}')
                with open("Data.json") as f:
                    file = json.load(f)
                    for i,j in file["Accounts"].items():
                        if i == Username:
                            data = j["Transactions"]            

                            for i in data:
                                if i["type"] == "Deposit":                
                                    InFlowAmount.setdefault(f'{i["timestamp"][-4:]}-{i["timestamp"][-8:-5]}', 0)
                                    InFlowAmount[f'{i["timestamp"][-4:]}-{i["timestamp"][-8:-5]}'] += 1 

                                else:
                                    OutFlowAmount.setdefault(f'{i["timestamp"][-4:]}-{i["timestamp"][-8:-5]}', 0)
                                    OutFlowAmount[f'{i["timestamp"][-4:]}-{i["timestamp"][-8:-5]}'] += 1


                    if len(InFlowAmount) > len(OutFlowAmount):
                        for i in InFlowAmount:
                            if i in OutFlowAmount:                
                                print(Fore.LIGHTGREEN_EX + f'   {i:<15}|            {InFlowAmount[i]:<12} |{OutFlowAmount[i]:>11}             |')
                            else:
                                print(Fore.LIGHTGREEN_EX + f'   {i:<15}|            {InFlowAmount[i]:<12} |{0:>11}             |')
                        
                        for k in OutFlowAmount:
                            if k not in InFlowAmount:
                                print(Fore.LIGHTGREEN_EX + f'   {k:<15}|            {0:<12} |{OutFlowAmount[k]:>11}             |')

                    else:
                        for i in OutFlowAmount:
                            if i in InFlowAmount:                
                                print(Fore.LIGHTGREEN_EX + f'   {i:<15}|            {InFlowAmount[i]:<12} |{OutFlowAmount[i]:>11}             |')
                            else:
                                print(Fore.LIGHTGREEN_EX + f'   {i:<15}|            {0:<12} |{OutFlowAmount[i]:>11}             |')
                        
                        for k in InFlowAmount:
                            if k not in OutFlowAmount:
                                print(Fore.LIGHTGREEN_EX + f'   {k:<15}|            {InFlowAmount[k]:<12} |{0:>11}             |')
 
            except Exception as e:
                print(Fore.LIGHTRED_EX + '\nSomething is wrong ! Try Again !!')
                StoreErrors(Username,e,"Summary Of Monthly In and Out")
                 
 
        elif(choose == '10'):
            print('\n',Fore.LIGHTWHITE_EX + " Summary Of Transfered Amount to Counterparty ".center(89,'='),'\n')
            try:
                Show_Loading('Generating Summary')
                count = -1
                SerialNo = 0
                with open("Data.json") as f:
                    file = json.load(f)
                    print(Fore.YELLOW + f'\n      CounterParty Name       |    Total Amount Transfered    |   Total times')
                    print(Fore.YELLOW + f"{78*'-'}")
                    for i,j in file['Accounts'].items():
                        if i==Username :
                            Record = j["Transactions"]  
                            for i in names:
                                count = 0 
                                Bal = 0  
                                Party = ""                 
                                for k in Record :
                                    if k["counterparty"] == i:
                                        Party = k["counterparty"]
                                        count += 1
                                        Bal += int(k["amount"])

                                if count != 0:
                                    SerialNo += 1
                                    print(Fore.YELLOW + f'{SerialNo:<3}.   {Party:<21}  |            {Bal:<19}|{count:>9}') 
                       
            except Exception as e:
                print(Fore.LIGHTRED_EX + '\nSomething is wrong ! Try Again !!')
                StoreErrors(Username,e,'Top Payee')


        elif(choose == '11'):
            print('\n',Fore.GREEN + ' RESET PIN '.center(90,'='))
            try:
                OldPIN = input(Fore.LIGHTWHITE_EX + "\nEnter Current PIN : ")
                with open('Data.json','r+') as f:
                    file = json.load(f)
                    for i,j in file["Accounts"].items():                        
                        if i==Username:                            
                            if int(OldPIN) == j["PIN"]:
                                NewPIN = GeneratePIN(Username,0)
                                j["PIN"] = int(NewPIN)
                                f.seek(0)
                                json.dump(file, f, indent=4)
                                f.truncate()
                                Show_Loading('Updating PIN')                          
                                print(Fore.LIGHTYELLOW_EX + "\n🎉 Your Security PIN Is Changed Successfully !")                
                           
            except Exception as e:
                print(Fore.LIGHTRED_EX + '\nSomething is wrong ! Try Again !!')
                StoreErrors(Username,e,'Change PIN')
            
        
        elif(choose == '0'):
            End = """\n╭────────────────────────────────── Thank You ────────────────────────────────────────╮
│                                                                                     │
│      ✨  Hope Your Work is Done Successfully !!                                     │
│      😊  Have A Good Day ! Visit Again !!                                           │
│                                                                                     │
╰─────────────────────────────────────────────────────────────────────────────────────╯\n"""

            print(Fore.GREEN + End)
            break
            
        else:
            print(Fore.LIGHTRED_EX + "\n⚠  Enter Correct Option (0-11) Nothing else")


def CreateAccount(Name,Mobile,Birthdate,Username,AccountType,PIN):
    """Create New Account"""
    try :
        with open("data.json") as f:
           data = json.load(f)
           
        data["Accounts"].setdefault(Username, {})
        data["Accounts"][Username]["Name"] = Name
        data["Accounts"][Username]["Account_Type"] = AccountType
        data["Accounts"][Username]["Mobile_No"] = Mobile
        data["Accounts"][Username]["Birth_Date"] = Birthdate
        data["Accounts"][Username]["PIN"] = PIN
        data["Accounts"][Username]["Balance"] = 0
        data["Accounts"][Username]["Transactions"] = list()

        with open("data.json", "w") as f:
          json.dump(data, f, indent=4)

    except Exception as e:
        print(Fore.LIGHTRED_EX + 'Something is wrong ! Try Again !!')
        StoreErrors(Username,e,"Adding Info Of New Account In Json")


if ProgramRunOrNot() == 0:
    print(Fore.LIGHTRED_EX + "\nThis Application Requires Python version greater than 3.8")
    exit()

if os.path.exists('Data.json') == 0:
    json_str = json.dumps(data, indent=4)
    with open("Data.json", "w") as f:
        f.write(json_str)   

if os.path.exists('Errors.log') == 0:
    title = ["Usernames","Errors","Source","Timestamp"]
    with open("Errors.log",'w') as f:
        f.write(f'Usernames , Errors , Source , Timestamp')

WelcomeScreen()
CreateLogin()

while(1):
    Folder = input(Fore.LIGHTWHITE_EX + "\n👉  Select Option (0-2) - ")
    if(Folder == '1'):       
       try:                 
            CreateUsername = input(Fore.LIGHTYELLOW_EX + "\nCreate UserName : ")
            with open('Data.json') as f:
                file = json.load(f)

                UsernamePresent = 0        
                for i in file["Accounts"]:  
                    if i == CreateUsername :
                        UsernamePresent = 1    
                        print(Fore.LIGHTRED_EX + 'This Username is Already Present , Create Differnt USername')
                        break
                
                if UsernamePresent == 1:
                    continue

            MobileNo = MobileNumber(CreateUsername)
            VerifyOTP(CreateUsername)            

            Name = input(Fore.LIGHTMAGENTA_EX + "\nEnter Your Name : ")
            
            BirthDate = GetBirthDate()
            
            if(BirthDate == 0) :
                break
            
            AccountType = AccountType()
            
            PIN = GeneratePIN(CreateUsername)

            CreateAccount(Name,MobileNo,BirthDate,CreateUsername,AccountType,PIN)

            LoadingTime()
            Success = """\n+----------------------------------------------------------+
|       🎉 Your Account Is Created Successfully !          |
+----------------------------------------------------------+\n"""
            print(Fore.LIGHTWHITE_EX + Success)
            Show_Loading()      

            MainProcess(CreateUsername)     
            break

       except Exception as e:
            print(Fore.LIGHTRED_EX + "\n⚠ Enter Only Digits NOT Charcters or Anything Else")
            StoreErrors(CreateUsername,ValueError,"Create An Account")

    elif(Folder == '2'):
        Username = CheckUsername()       
        PIN = CheckPIN(Username)        
        MainProcess(Username)
        break
    
    elif(Folder == '0'):
        print(Fore.LIGHTYELLOW_EX + "\nTHANK YOU 🙏 ! HAVE A NICE DAY !!")
        break

    else:
        print(Fore.LIGHTRED_EX + "\n⚠  Choose Correct Option (0-2) Nothing Else!")