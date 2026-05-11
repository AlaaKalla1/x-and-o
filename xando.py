from tkinter import *
import random



def Pa():
    global p, aika , systemi
    p = random.choice(pt)
    xx.config(text=p.upper() + " vuoro")
    for i in range(3):
        for j in range(3):
            pet[i][j]['text'] = ""
    aa()
    if systemi and p == 'o':
        sl()




def sv(i, j):
    global p, aika
    if aika:
        ik.after_cancel(aika)
        aika = None

    if pet[i][j]['text'] == "" and not tv():
        pet[i][j]['text'] = p
        tpt()
        if systemi and p == 'o':
            sl()




def sl():
    if tv():
        return

    vt = [(i, j) for i in range(3) for j in range(3) if pet[i][j]['text'] == ""]
    if vt:
        i, j = random.choice(vt)
        pet[i][j]['text'] = p
        tpt()




def aa():
    global aika
    aika = ik.after(12000, vv)





def vv():
    global p, aika
    if aika:
        ik.after_cancel(aika)
        aika = None

    p = 'o' if p == 'x' else 'x'
    xx.config(text=p.upper() + " vuoro")
    if systemi and p == 'o':
        sl()
    else:
        aa() 

def tv():
    for i in range(3):
        if pet[i][0]["text"] == pet[i][1]["text"] == pet[i][2]["text"] != "":
            return True
    for j in range(3):
        if pet[0][j]["text"] == pet[1][j]["text"] == pet[2][j]["text"] != "":
            return True
    if pet[0][0]["text"] == pet[1][1]["text"] == pet[2][2]["text"] != "":
        return True
    elif pet[0][2]["text"] == pet[1][1]["text"] == pet[2][0]["text"] != "":
        return True
    else:
        return False




def tt():
    for i in range(3):
        for j in range(3):
            if pet[i][j]['text'] == "":
                return False
    return True






def tpt():
    global p, aika

    if tv():
        V = p.upper()
        xx.config(text=V + " voitti!")
        if aika:
            ik.after_cancel(aika)
            aika = None
        return  
    elif tt():
        xx.config(text="tasapeliin!")
        if aika:
            ik.after_cancel(aika)
            aika = None
        return  

    p = 'o' if p == 'x' else 'x'
    xx.config(text=p.upper() + " vuoro")
    if systemi and p == 'o':
        sl()
    else:
        aa()





def vav(vast):
    global systemi
    systemi = vast
    Pa()






ik = Tk()

ik.title("X&O peli")

pt = ("x", "o")

p = ""

systemi = False

xx = Label(ik, font=('consolas', 40))
xx.pack(side="top")

chb = Button(ik, text="pelaa toinen kanssa", command=lambda: vav(False))
chb.pack()

ccb = Button(ik, text="pelaa yksin", command=lambda: vav(True))
ccb.pack()

tfs = Frame(ik)
tfs.pack()

pet = [[0 for _ in range(3)] for _ in range(3)]


for i in range(3):
    for j in range(3):
        pet[i][j] = Button(tfs, text="", font=('consolas', 50), width=4, height=1,
                                     command=lambda i=i, j=j: sv(i, j))
        pet[i][j].grid(row=i, column=j)


aika = None




ik.mainloop()
