from tkinter import *
from datetime import date

def calc():
    # Get day, month, year from three entries
    d = int(day.get())
    m = int(month.get())
    y = int(year.get())
    
    today = date.today()
    age = today.year - y
    if (today.month, today.day) < (m, d):
        age -= 1
    
    result["text"] = "Age: " + str(age)

root = Tk()
root.title("Age Calculator")

# Day, Month, Year entries
Label(root, text="Day").pack()
day = Entry(root)
day.pack()

Label(root, text="Month").pack()
month = Entry(root)
month.pack()

Label(root, text="Year").pack()
year = Entry(root)
year.pack()

Button(root, text="Calculate Age", command=calc).pack()
result = Label(root, text="")
result.pack()

root.mainloop()
