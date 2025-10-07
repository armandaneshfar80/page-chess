from tkinter import *

windo = Tk()
windo.title("page chess")
windo.geometry("392x368")
windo.config(background="white")
windo.resizable(False,False)




for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 0:
            color = "white"
        else:
            color = "green"
        btn = Button(windo,font=("arial",17),width=3,height=1,bg=color,state=DISABLED)
        btn.grid(row=i,column=j)


windo.mainloop()