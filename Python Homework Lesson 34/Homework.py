import tkinter as tk
from datetime import date

def calculateAge():
    name = nameEntry.get()
    day = int(dayEntry.get())
    month = int(monthEntry.get())
    year = int(yearEntry.get())
    today = date.today()
    birthday = date(year, month, day)
    age = today.year - year




    if (today.month, today.day) < (month, day):
        age -= 1
    if birthday > today:
        resultLabel.config(text="Birthday cannot be in the future!")
    else:
        resultLabel.config(text="Helo " + name + "! You are " + str(age) + " years old!")




window = tk.Tk()
window.title("AgeCalculator App")
window.geometry("400x400")




titleLabel = tk.Label(window, text="Age Calculator App", font=("Arial", 18))
titleLabel.grid(row=0, column=0, columnspan=2, pady=20)
tk.Label(window, text="Name:").grid(row=1, column=0, padx=10, pady=10)
nameEntry = tk.Entry(window)
nameEntry.grid(row=1, column=1)





tk.Label(window, text="Date:").grid(row=2, column=0, padx=10, pady=10)
dayEntry = tk.Entry(window)
dayEntry.grid(row=2, column=1)
tk.Label(window, text="Month:").grid(row=3, column=0, padx=10, pady=10)
monthEntry = tk.Entry(window)
monthEntry.grid(row=3, column=1)



tk.Label(window, text="Year:").grid(row=4, column=0, padx=10, pady=10)
yearEntry = tk.Entry(window)
yearEntry.grid(row=4, column=1)

calculateButton = tk.Button(window, text="Calculate Age", command=calculateAge)
calculateButton.grid(row=5, column=0, columnspan=2, pady=20)
resultLabel = tk.Label(window, text="", font=("Arial", 12))
resultLabel.grid(row=6, column=0, columnspan=2)

window.mainloop()