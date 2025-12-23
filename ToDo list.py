task=[]
def show_menu():
    print("\n TO DO LIST MENU: ")
    print("1.Add task. ")
    print("2.View task. ")
    print("3.Mark task as completed. ")
    print("4.Delete Task. ")
    print("5.Exit. ")

while True:
    show_menu()
    choice = input("Enter your choice(1-5): ")
    if choice=="1":
       task_name = input("Enter task: ")    
       task.append({"task":task_name,"Done":False})
       print("Task added successfully.....")
    elif choice=="2":
       if not task:
          print("No Task available!")
       else:
          print("\n Your tasks: ")
          for i,t in enumerate(task):
            status="Done" if t["Done"] else "NOT DONE"
            print (f"{i+1}.{t['task']} - {status}")
    elif choice=="3":
        if not task:
            print("No Task to mark!!")
        else:
         task_num=int(input("Enter task number to mark complete: "))-1
        if 0<=task_num <len(task):
            task[task_num]["Done"] = True
            print("Task marked as completed!!")
        else:
            print("Invalid task number....")
    elif choice == "4":
        if not task:
           print("No Task to Delete.")
        else:
           task_num=int(input("Enter Task Number to be Deleted:"))-1
           if 0<=task_num < len(task):
                  deleted=task.pop(task_num)
                  print(f"task '{deleted['task']}' deleted.")
           else:
            print("Invalid Task Number!")
    elif choice == "5":
        print("Existing TO DO List!!")
        break
    else:
        print("Invalid Choice.....")

   