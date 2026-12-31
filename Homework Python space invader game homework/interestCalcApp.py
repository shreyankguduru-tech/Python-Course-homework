from tkinter import *

root = Tk()
root.geometry("400x400")
root.title("Age Calculator pp")

Label(root, text="InterestCalculator", font=("Arial", 18)).pack(pady=10)

Label(root, text="Principal Amount").pack()
principalEntry = Entry(root)
principalEntry.pack()

Label(root, text="Time (Years)").pack()
timeEntry = Entry(root)
timeEntry.pack()

Label(root, text="Rate of Interest (%)").pack()
rateEntry = Entry(root)
rateEntry.pack()

def calculateInterest():
    principal = float(principalEntry.get())
    time = float(timeEntry.get())
    rate = float(rateEntry.get())

    simpleInterest = (principal * time * rate) / 100
    compoundInterest = principal * (1 + rate / 100) ** time - principal

    simpleLabel.config(text="Simple Interest: " + str(round(simpleInterest, 2)))
    compoundLabel.config(text="Compound Interest: " + str(round(compoundInterest, 2)))

Button(root, text="Calculate", command=calculateInterest).pack(pady=15)

simpleLabel = Label(root, text="Simple Interest: ")
simpleLabel.pack()

compoundLabel = Label(root, text="Compound Interest: ")
compoundLabel.pack()

root.mainloop()