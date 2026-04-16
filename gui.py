from tkinter import *
from tkinter import messagebox
from age_checker import check_age

def handle_check_age():
    try:
        age=int(age_entry.get())
        result=check_age(age)
        result_label.config(text=result)
    
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid positive age.")


root = Tk()
root.title("Age Checker")
root.geometry("300x220")

title_label=Label(root,text="Age Checker")
title_label.pack(pady=10)

age_label = Label(root,text="Enter your age.")
age_label.pack()

age_entry=Entry(root)
age_entry.pack()

check_button = Button(root,text="Check Age", command=handle_check_age)
check_button.pack(pady=10)

result_label=Label(root,text="")
result_label.pack()

root.mainloop()


    #What does from age_checker import check_age allow gui.py to do?
    #It allows the "check_age" definition within the "age_checker" file to be executed, thereby running the program's content in a GUI.

    #What does root = Tk() create?
    #Using that function creates a new window, which displays what we created in the `age_checker` file inside a message box.
    #What does root.mainloop() do?
    #It performs a specific function—unlike using `run` in Python—whereby, once invoked, it does not execute again; instead, by using `root.mainloop`, the program continues to run even if we modify the response.

    #What is the difference between a Label and an Entry?
    #A "Label" is the message or guide that tells you what you need to do, and an "Entry" is the box where you type what the Label instructs you to.
    #What does .pack() do?
    #It ensures that the function we add—whether in "title," "age_label," or "age_entry"—is displayed within the window.

    #What does age_entry.get() return?
    #It must return the structure defined within the imported module—specifically in `check_age`—indicating whether the person is an adult or a minor, and ensuring that the age cannot be negative.
    #Why do we convert it with int() before sending it to check_age()?
    #Since we have "init" within the program, it accepts only numbers.

    #Why do we write command=handle_check_age instead of command=handle_check_age()?
    #Because we write inside a variable, which is the button, and it is not necessary to add "()" because it is inside the button function.
    #What happened when you tried letters or a negative number?
    #It will display an error in both cases: if we enter letters, it will indicate that the input is invalid—since it accepts only numbers—and if we enter negative numbers, a message will appear stating that negative numbers are not allowed.

    #What are the two places where ValueError could happen in handle_check_age()?
    #Within the "try" and "except" blocks—since these are the sections where an error might occur within the window—this applies if the number is negative and the input field is restricted to accepting only numbers.
    #Why is a messagebox better than letting the GUI crash?
    #It has a better presentation, and furthermore, it shows exactly the type of error contained in the answer, along with an explanation of the error and what should not be done.