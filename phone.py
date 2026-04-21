import os
import time
vpn = "off"
airplane = "off"
storage = 20
bsm = "off"
battery = 100
pytmbal = 0
ytprem = False
nment = False
security = True

def wifi_setup():
   print("Setting up wifi...")
   time.sleep(2)
   print("choose a network")
   print("     Loading")
   time.sleep(1)
   if os.path.exists("wifi_card"):
      clr()
      print("wifi card found!")
      time.sleep(2)
      print("settings up wifi card")
      print("")
      print("         ...")

   else:
      print("couldnt connect to wifi please restart and try again")
      print("continue without wifi? (y/n)")
      cww = input("")
      if cww == "y":
         pass
      
         
        
    
   
   
    

def clr():
    os.system('cls' if os.name == 'nt' else 'clear')

def check_sim_existence(simcardinfo):
    if os.path.exists(simcardinfo):
        print(' sim card connected')
    else:
        print(" no sim card found")

def check_wifi_existence(wificard):
    if os.path.exists(wificard):
        print(' wifi connected')
    else:
        print(" wifi not connected")

def check_notification_existence(notification):
    if os.path.exists(notification):
        print(' 1 new notification')
    else:
        print(" no new notification")


simcardinfo = "simcard"



wificard = "wifi_card"


notification = "notification"

print("PYPHONE")
print("Version = 2.2.1")
print("type RUN to start")
Run = input("")

   
time.sleep(3)
clr()
time.sleep(2)
print("_____________")
print("|            |")
print("|   PYLIX    |")
print("|____________|")
time.sleep(5)
clr()
time.sleep(2)
print('Starting')
time.sleep(5)
clr()
time.sleep(5)
print("Welcome!")
time.sleep(2)
clr()
time.sleep(1)
print("setting up your device")
time.sleep(10)
clr()
time.sleep(1)
print("      set up googol")
print(" ")
print(" enter your googol account")
googleacc = input("")
print("")
print("          ...")
time.sleep(2)
clr()
time.sleep(1)
print("Enter your name")
name = input("")
print("")
print("      ...")
time.sleep(2)
clr()
wifi_setup()
time.sleep(1)

print("Finishing off")
time.sleep(5)





while True:
 clr()
 if bsm == "on":
     battery = battery - 0.5
 else:
     battery = battery - 1
     
 if battery == 0:
     print("battery low")
     time.sleep(2)
     break
 print("info:")


 # Example usage
 print(" battery:",battery,"%")
 check_sim_existence(simcardinfo)
 check_wifi_existence(wificard)
 

 print("options:")
 print(" settings")
 print(" apps")

 option = input("")
 if option == "shutdown":
    shutdownyousure = input("are you sure")
    if shutdownyousure == "yes":
       print("shutting down...")
       time.sleep("3")
       break
 if option == "apps":
     clr()
     print("apps:")
     print("metube")
     print("pytm")
     print("azazon")
     
     optiona2 = input("")

     if optiona2 == "azazon":

        if optiona2 == "azazon":
         if os.path.exists("wifi_card"):
          clr()
          azasearch = input("what do you want to buy")
          print("are you sure you want to buy (y/n)",azasearch)
          azasearch2 = input("")
          if azasearch2 == "y":
              clr()
              print("you sure? (y/n)")
              azasearch3 = input("")
              if azasearch3 == "y":
                  if pytmbal>4:
                      pytmbal = pytmbal - 5
                      clr()
                      print("successfully purchased")
                      time.sleep(5)
                      continue
                  else:
                      print("insifficent balance!")
                      time.sleep(5)
                      continue
                 
         else:
           print("connect to the internet!")
         

     if optiona2 == "pytm":
         
         clr()
         if os.path.exists("wifi_card"):
          print(" _____________")
          print("|    ____     | ")
          print("|   |    |    |")
          print("|   |____|    |")
          print("|  /      \   |")
          print("| |        |  |")
          print("|_____________|")
          print("Name =",name)
          print("age = N/A")
          print("balance =",pytmbal)
          time.sleep(5)
          continue
         
         else:
            print("connect to internet")

     if optiona2 == "metube":
        if os.path.exists("wifi_card"):
            if airplane == "off":
             storage = storage + 1
             clr()
             
             if ytprem == True:
              print("[>] Youtube Premium")
              print("______________________")
              print("|                     |")
              print("|                     |")
              print("|   ROBLOX TUTORIAL   |")
              print("| []                  |")
              print("|_/|\_________________|")
              print(" Roblox brookhaven tutorial")
              print(" by itzgameryt")
              print("")
              print("")
              print("")
              print("______________________")
              print("|                     |")
              print("|                     |")
              print("|   Arsenal Gameplay  |")
              print("| []                  |")
              print("|_/|\_________________|")
              print(" roblox arsenal pro gameplay")
              print(" by LLunixx")
              print("")
              print("")
              print("")
              waiter = input("")

             else: 
              print("[>] Youtube")
              print("______________________")
              print("|                     |")
              print("|                     |")
              print("|   ROBLOX TUTORIAL   |")
              print("| []                  |")
              print("|_/|\_________________|")
              print(" Roblox brookhaven tutorial")
              print(" by itzgameryt")
              print("")
              print("AD")
              print("Samung new clear tv! starting at 9000000$")
              print("")
              print("")
              print("______________________")
              print("|                     |")
              print("|                     |")
              print("|   Arsenal Gameplay  |")
              print("| []                  |")
              print("|_/|\_________________|")
              print(" roblox arsenal pro gameplay")
              print(" by LLunixx")
              print("")
              print("")
              print("")
              print("Buy youtube premium rn!!")
              print(" only for 2$ not hack!1!111!")
              print(" type buyfreeytprem to claim")
              ytpremclaim = input("")
              if ytpremclaim == "buyfreeytprem":
                  print("are you sure you want to 'buy totally not hack yt premium11!!' for 2$ (y/n)")
                  ytpremclaimf = input("")
                  if ytpremclaimf == "y": 
                      if security == True:
                        pytmbal = pytmbal - 2
                        ytprem = True
                        print("purchase succesfull")
                        time.sleep(5)
                        continue
                      else:
                         print("YOU HAVE BEEN HACKED!!!")
                         time.sleep(223232323)

                 
    
            else:
                clr()
                print("connect to the internet")
                time.sleep(2)
                continue
             

            
        else:
            clr()
            print("Connect to internet")
            time.sleep(2)
            continue

         

   
     
 if option == "settings":
     clr()
     print("wireless and networks")
     print("storage")
     print("battery")
     print("security")
     option2 = input("")
     if option2 == "network":
         clr()
         print("wifi")
         print("Airplane mode")
         print("VPN")
         print("bluetooth")
         option3 = input("")
         if option3 == "bluetooth":
            print("your device dosent support bluetooth!")
            time.sleep(2)
            continue
         if option3 == "wifi":
          clr()
          print("Status = Connected")
          print("type = wired")
          time.sleep(2)
          continue
         if option3 == "airplane mode":
             clr()
             print("status",airplane)
             option31 = input("")
             if option31 == "on":
                 airplane = "on"
                 continue

         if option3 == "vpn":
             clr()
             print("VPN",vpn)
             option321 = input("")
             if option321 == "on":
                 vpn = "on"
                 continue


     if  option2 == "storage":
        clr()
        print("Storage:",storage,"/100")
        time.sleep(5)
        continue

     if option2 == "battery":
        clr()
        print("battery:",battery,"%")     
        print("battery saving mode =",bsm)
        option21 = input("")
        if option21 == "on":
            bsm = "on"

        if option21 == "off":
            bsm = "off"

     if option2 == "security":
         clr()
         if security == True:
           print("Your Phone is protected my Axon antivirus")
         else:
            print("You are no longer being protected")
         print("options:")
         print("scan")
         if security == True:
           print("disable security")
         else:
            print("enable security")
         option211 = input("")
         if option211 == "scan":
             clr()
             print("scanning for viruses")
             time.sleep(4)
             print("scanning files")
             time.sleep(2)
             print("scanning system directories")
             time.sleep(5)
             print("scan done!")
             time.sleep(4)
             continue
         if option211 == "disable":
             print("disabling all shields")
             time.sleep(5)
             clr()
             print("please wait!")
             time.sleep(5)
             security = securtiy = False
             print("security desabled")
             time.sleep(2)
             continue   

             
             

        
        
    


          
        
          
        
    









