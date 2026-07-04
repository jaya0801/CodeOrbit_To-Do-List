print("1.Add  Task")
print("2.view Tasks")
print("3.Remove Task")
print("4.Exit")
tasks=[]
while True:
 user=int(input(" Choose the correct option:"))


 if user==1:
    task=input("Enter a new task:")
    tasks.append(task)
    print("Task Added sucessfully")     

 elif user==2:
     if len(tasks)==0:
         print("no tasks available")
     else:
           for task in tasks:
             print(task)
 elif user==3:
    task_name=input("Enter  the task name to remove:")
    if task_name in tasks:
        tasks.remove(task_name)
        print("Task succesfully removed")
    else:
         print("task not found!")
    
 elif user==4:
    print("Exit")
    break 
         
         
