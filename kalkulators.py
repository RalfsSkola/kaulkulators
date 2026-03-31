from tkinter import*
import tkinter as tk
from tkinter import ttk
from math import*



MansLogs=Tk()
MansLogs.title('kalkulators')
MansLogs.geometry("400x450")


#================================================================================================================
def btnClick(number):
    current=e.get()# nolasa esošo skaitli
    e.delete(0,END) # nodzēš
    newNumber=str(current)+str(number) #veido skaitļu rindu
    e.insert(0,newNumber) # ievieto displejā
    return 0
#================================================================================================================
def btnCommand(command):
    global number #jāiegaumē skaitlis un darbība
    global mathOp #matemātiskais oper
    global num1
    mathOp=command
    num1=(float(e.get()))
    e.delete(0,END)
    return 0
#================================================================================================================
    
def vienads():
    global num2
    num2=(float(e.get()))
    result=0
    if mathOp=="+":#Operators +
        result=num1+num2
    elif mathOp=="-":
        result=num1-num2
    elif mathOp=="*":
        result=num1*num2
    elif mathOp=="/":
        result=num1/num2
    else:
        result=0
    e.delete(0,END)
    e.insert(0,str(result))
    return 0
#================================================================================================================

def Clear():
    e.delete(0,END)
    num1=0
    mathOp=""
    return 0
#================================================================================================================

def sakne():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=sqrt(num1)
    e.delete(0,END)
    e.insert(0,num1)
    return 0
#================================================================================================================
def kvad():
    global operator
    global num1
    global mathOp
    num1=(float(e.get())**2)
    e.delete(0,END)
    e.insert(0,num1)
    return 0
#================================================================================================================    
def logoritms():
    global operator
    global mathOp #matemātiskais operators
    global num1
    num1=(float(e.get()))
    num1=log(num1)
    e.delete(0,END)
    e.insert(0,str(num1))
    return 0
#================================================================================================================
e=Entry(MansLogs,width=15,bd=15,bg="white",font=("arial black",20)) 
e.grid(row=0,column=0,columnspan=4)  # ievieto režģī



#================================================================================================================
btnCl=Button(MansLogs,text='C',padx='40',pady='20',bg="dark green", command=Clear)
btnCl.grid(row=1,column=0)
btnDiv=Button(MansLogs,text='/',padx='40',pady='20',bg="dark green", command=lambda:btnCommand("/"))
btnDiv.grid(row=1,column=3)
btnSak=Button(MansLogs,text='√',padx='40',pady='20',bg="dark green",command=sakne)
btnSak.grid(row=1,column=1)
btnKv=Button(MansLogs,text='x²',padx='40',pady='20',bg="dark green",command=kvad)
btnKv.grid(row=1,column=2)




#================================================================================================================
btn7 =Button(MansLogs, text='7', padx=40, pady=20,bg="green", command=lambda: btnClick(7))
btn7.grid(row=2, column=0)

btn8=Button(MansLogs,text='8',padx='40',pady='20',bg="green", command=lambda: btnClick(8))
btn8.grid(row=2,column=1) 
btn9=Button(MansLogs,text='9',padx='40',pady='20',bg="green", command=lambda: btnClick(9))
btn9.grid(row=2,column=2 )
btnMul=Button(MansLogs,text='x',padx='40',pady='20', bg="dark green",command=lambda:btnCommand("*"))
btnMul.grid(row=2,column=3)

btn4=Button(MansLogs,text='4',padx='40',pady='20',bg="green", command=lambda: btnClick(4))
btn4.grid(row=3,column=0)
btn5=Button(MansLogs,text='5',padx='40',pady='20',bg="green", command=lambda: btnClick(5))
btn5.grid(row=3,column=1)
btn6=Button(MansLogs,text='6',padx='40',pady='20',bg="green", command=lambda: btnClick(6))
btn6.grid(row=3,column=2)
btnMin=Button(MansLogs,text='-',padx='40',pady='20',bg="dark green",command=lambda:btnCommand("-"))
btnMin.grid(row=3,column=3)

btn1=Button(MansLogs,text='1',padx='40',pady='20',bg="green", command=lambda: btnClick(1))
btn1.grid(row=4,column=0)
btn2=Button(MansLogs,text='2',padx='40',pady='20',bg="green", command=lambda: btnClick(2))
btn2.grid(row=4,column=1)
btn3=Button(MansLogs,text='3',padx='40',pady='20',bg="green", command=lambda: btnClick(3))
btn3.grid(row=4,column=2)
btnSum=Button(MansLogs,text='+',padx='40',pady='20',bg="dark green",command=lambda:btnCommand("+"))
btnSum.grid(row=4,column=3)

btn0=Button(MansLogs,text='0',padx='40',pady='20',bg="green", command=lambda: btnClick(0))
btn0.grid(row=5,column=1)
btnZim=Button(MansLogs,text='+/-',padx='40',pady='20',bg="green",)
btnZim.grid(row=5,column=0)

btnVie=Button(MansLogs,text='=',padx='40',pady='20',bg="yellow", command=vienads)
btnVie.grid(row=5,column=3)

btnLog=Button(MansLogs,text='log',padx='40',pady='20',bg="dark green",command=logoritms)
btnLog.grid(row=5,column=2)

#================================================================================================================
MansLogs.mainloop()