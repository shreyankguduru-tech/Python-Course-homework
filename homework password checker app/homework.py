from tkinter import *

window = Tk()
window.geometry("400x400")
window.title("LengthConvter App")

def checkStrength():
    password = passwordEntry.get()
    passwordLength = len(password)

    if passwordLength <= 5:
        strengthLabel.config(text="Weak", fg="red")
    elif passwordLength <= 8:
        strengthLabel.config(text="Medium", fg="yellow")
    elif passwordLength <= 12:
        strengthLabel.config(text="Strong", fg="lightgreen")
    else:
        strengthLabel.config(text="Very Strong", fg="darkgreen")

titleLabel = Label(window, text="Password Strength Checker", font=("Arial", 16))
titleLabel.pack(pady=20)

passwordLabel = Label(window, text="Enter your password:")
passwordLabel.pack(pady=10)

passwordEntry = Entry(window, show="*", width=30)
passwordEntry.pack(pady=10)

checkButton = Button(window, text="Check Strength", command=checkStrength)
checkButton.pack(pady=20)

strengthLabel = Label(window, text="", font=("Arial", 18))
strengthLabel.pack(pady=10)

window.mainloop()