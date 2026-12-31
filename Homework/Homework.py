from tkinter import *

window = Tk()
window.title("Length Converter App")
window.geometry("400x400")

def convertLength():
    inches = float(entry.get())
    centimeters = inches * 2.54
    result.config(text=str(centimeters) + " cm")

label = Label(window, text="Enter length in inches:")
label.pack(pady=20)

entry = Entry(window)
entry.pack(pady=10)

button = Button(window, text="Convert", command=convertLength)
button.pack(pady=20)

result = Label(window, text="")
result.pack(pady=10)

window.mainloop()