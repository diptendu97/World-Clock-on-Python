from datetime import datetime
import pytz
from tkinter import *


root = Tk()
root.geometry("500x400")

def times():
    home = pytz.timezone('Asia/kolkata')
    local_time = datetime.now(home)
    current_time = local_time.strftime("%H:%M:%S")
    clock.config(text= current_time)
    name.config(text="India")
    clock.after(1000,times)

    home = pytz.timezone('Australia/Sydney')
    local_time = datetime.now(home)
    current_time = local_time.strftime("%H:%M:%S")
    clock1.config(text=current_time)
    name1.config(text="Australia")
    clock1.after(1000, times)

    home = pytz.timezone('Europe/Paris')
    local_time = datetime.now(home)
    current_time = local_time.strftime("%H:%M:%S")
    clock2.config(text=current_time)
    name2.config(text="France")
    clock2.after(1000, times)

    home = pytz.timezone('Africa/Cairo')
    local_time = datetime.now(home)
    current_time = local_time.strftime("%H:%M:%S")
    clock3.config(text=current_time)
    name3.config(text="Egypt")
    clock3.after(1000, times)

    home = pytz.timezone('America/Mexico_City')
    local_time = datetime.now(home)
    current_time = local_time.strftime("%H:%M:%S")
    clock4.config(text=current_time)
    name4.config(text="Mexico")
    clock4.after(1000, times)

    home = pytz.timezone('Pacific/Galapagos')
    local_time = datetime.now(home)
    current_time = local_time.strftime("%H:%M:%S")
    clock5.config(text=current_time)
    name5.config(text="Galapagos")
    clock5.after(1000, times)

name = Label(root,font = "times 20 bold")
name.place(x=30,y=5)
clock = Label(root, font = "times 25 bold")
clock.place(x=10,y=40)
nota = Label(root, text= "Hours Minutes Seconds", font= "times 10 bold")
nota.place(x=10,y=80)

name1 = Label(root,font = "times 20 bold")
name1.place(x=330,y=5)
clock1 = Label(root, font = "times 25 bold")
clock1.place(x=310,y=40)
nota1 = Label(root, text= "Hours Minutes Seconds", font= "times 10 bold")
nota1.place(x=310,y=80)

name2 = Label(root,font = "times 20 bold")
name2.place(x=30,y=125)
clock2 = Label(root, font = "times 25 bold")
clock2.place(x=10,y=160)
nota2 = Label(root, text= "Hours Minutes Seconds", font= "times 10 bold")
nota2.place(x=10,y=200)

name3 = Label(root,font = "times 20 bold")
name3.place(x=330,y=125)
clock3 = Label(root, font = "times 25 bold")
clock3.place(x=310,y=160)
nota3 = Label(root, text= "Hours Minutes Seconds", font= "times 10 bold")
nota3.place(x=310,y=200)

name4 = Label(root,font = "times 20 bold")
name4.place(x=30,y=225)
clock4 = Label(root, font = "times 25 bold")
clock4.place(x=10,y=260)
nota4 = Label(root, text= "Hours Minutes Seconds", font= "times 10 bold")
nota4.place(x=10,y=300)

name5 = Label(root,font = "times 20 bold")
name5.place(x=330,y=225)
clock5 = Label(root, font = "times 25 bold")
clock5.place(x=310,y=260)
nota5 = Label(root, text= "Hours Minutes Seconds", font= "times 10 bold")
nota5.place(x=310,y=300)

times()

root.mainloop()
