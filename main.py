import json
from datetime import datetime 
import os

path_desktop=r'C:\Users\Acer\Desktop'
file_path = os.path.join(path_desktop, 'task.json')

def open_data():
    if not os.path.exists(file_path):
        initial_list=[]
        save_data(initial_list)
        return initial_list
     
    with open (file_path,'r') as f:
        return json.load (f)
    
def save_data(data):
    with open(file_path,'w') as file:
        json.dump(data, file, indent=4)

var= open_data ()

if not var:
    print (" Welcome. Let us add your fist habit:0")
    new_habit=input("enter your habit:")

    habit_entry={
        "habit_name": new_habit,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "streak":0,
        "Status":"not complete"
    }

    var.append (habit_entry)
    save_data(var)
    print (f"Great{habit_entry} is now in your Desktop: Well done")

print("____YOUR CURRENT HABITS____")
for items in var:
    print(f"[*] {items['habit_name']} (Started: {items['created_at']})streak:{items['streak']}")


while True:
    print("\n1. Add Habit\n2. View Habit\n3. Complete Habit\n 4. Delete Habit\n5. Exit")

    user_input=int(input("Enter the number associated with what you want to do:"))
    
    if user_input==1:
        ip1=input("what habit do you want to add")
        habit_entry={
            "habit_name": ip1,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "streak":0,
            "Status":"not complete"
        }

        var.append(habit_entry)
        save_data(var)
        print(var)

    elif user_input==2:
        print(var)

    elif user_input==3:
        print("\nWhich habit did you complete?")
        for i, item in enumerate(var, 1):
            print(f"{i}. {item['habit_name']}")
        
        index= int(input("Enter the index of a habit you wan tot complete"))-1
        
        if 0<= index< len(var):
            var[index]['status']="completed"
            var[index]['streak']+=1
            save_data(var)
            print(f"your current list{var}")
        else:
            print("invalid index")
    
    elif user_input==4:
        print("\nWhat habit do you want to delete:")
        for i, item in enumerate(var, 1):
            print(f"{i}. {item['habit_name']}")

        index_1 = int(input("Enter the number to delete: "))-1
        if 0 <=index_1 < len(var):
            removed = var.pop(index_1) 
            save_data(var)
            print(f"Deleted: {removed['habit_name']}")
        else:
            print("Invalid number.")    
    elif user_input==5:
        print("GoodBye Mate :)")
        break
   