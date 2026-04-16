def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age >= 18:
        return "You are an adult"
    else:
        return "You are a minor."
    #Why is check_age() returning a string instead of printing it?
    #Because It is not specifying any command that would require it to meet that criterion—such as referencing a specific function—in order to execute `check_age`.
    #What is the benefit of keeping this logic in a separate file?
    #To ensure that the functions operate correctly and in accordance with the specific rules".

if __name__ == "__main__":
    user_age = int(input("Enter your age: "))
    result = check_age(user_age)
    print(result)
    #What does if __name__ == "__main__": do?
    #It enables the `def` function to run within the `if __name__ == "__main__":` block, helping to display the program in the terminal.
    #Why is it useful when a file might also be imported somewhere else?
    #To determine whether the program is functioning correctly or if it contains any flaws.

