import random
import time

def printHeadline(subject, action, object):
    prefixes = ["Breaking News", "Exclusive", "Shocking News", "Flash News"] 
    headline = f"{random.choice(prefixes)}: {subject} {action} {object}."
    print("\n" + headline)

print("\n______ Welcome to 'Fun Flash Headlines' ______")

desi_subs = [
    "Chai wala uncle",
    "Rishta auntie",
    "Babar Aazam",
    "Cricket fan boy",
    "Kiryana shopkeeper",
    "Shadi hall waiter",
    "Nawaz Shareef",
    "Ishtiyaq Sahab",
    "The Prime Minister",
    "Imran Khan",
]
desi_act = [
    "eating samosas",    
    "sleeping on field",    
    "running backwards",    
    "fighting over chai bill",    
    "fighting with referee",    
    "dancing bhangra",    
    "running after goat",    
    "singing old filmi song",    
    "talking to crowd",    
    "fighting for a candy",    
]
desi_obs = [
    "at Lahore food street",
    "in Sunday bazaar",
    "on Minar-e-Pakistan roof",
    "during mehndi function",
    "in marriage hall",
    "at cricket stadium",
    "at chai dhaba",
    "on GT Road",
    "inside rickshaw",
    "at bus adda",
]

while True:
    print("\n\t_____ Main Menu_____\n\n")
    print("Select Category:")
    print("1. Desi Headlines")
    print("2. Add Something")
    print("0. Exit")
    choice = int(input("Enter Your Choice: "))

    if (choice == 1):
       
        while True:
            d_subject = random.choice(desi_subs)
            d_action = random.choice(desi_act)
            d_object = random.choice(desi_obs)

            time.sleep(0.2)
            printHeadline(d_subject, d_action, d_object)
            user_choice = input("Do you want another headline? (yes/no): ").strip()
        
            if(user_choice == "no"):
                break
    elif(choice == 2):
        name = str(input("Enter your name: "))
        desi_subs.append(name)
        print("Your name is added to list.")
    elif(choice == 0):
        break
    else:
        print("Invalid choice! please try again!")

print("Good Bye! Have a great day!")