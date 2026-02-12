import tkinter as tk
'''Imports Tkinter module 
tk is an alias for easy access'''

def press(v):
    entry.insert(tk.END,v)
'''Called when s number or operator button is clicked
Inserts the pressed value at the end of Entry widget'''

#clear function
def clear():
    entry.delete(0,tk.END)
    '''Clears the calculator screen
    Delets all characters from index 0 to END'''

    
#Calculation function
def calc():
    try:
        result= eval(entry.get())
        '''entry.get() retrives the expression(e.g. 5+3)
        eval() evaluates the string as a Python expression'''
        
        entry.delete(0,tk.END)
        '''clear the old expression'''
        entry.insert(0,result)
        '''displays the result of expression'''
        
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"ERROR!!!!")
        '''Handles invalid expressions(ex: 5++)
        Displays "ERROR!!!!" instead of crashing'''
        

#Main window creation
root=tk.Tk()
'''creates the main application window'''

root.title("Calculator")
'''sets window title'''

root.configure(bg="#1e1e1e")
'''sets the background color(dark theme)'''

root.resizable(False,False)

#Entry widgets(Display screen)
entry=tk.Entry(
    root,
    font=("Times new Roman",20),
    bg="#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)
'''Acts as   '''


entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
'''place entry at top
columnspan=4 makes it streach'''

#Button Labels
buttons=[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]
'''Represent calculator buttons stored in list to reduce repetitive code'''

#Dynamic Button Creation
r=1
c=0
'''Rows and column counters for grid layout'''

for b in buttons:#iterates through each button label
    cmd=calc if b== "=" else lambda x=b: press(x)
    '''if button is "=",ca; calc()
    otherwise call press() with the button value
    lambda x=b prevents late binding issue'''
    
    tk.Button(
        root,
        text=b,
        command=cmd,#these threelines creates buttons widgets
        font=("Calibri",14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        #Operator buttons are Orange,Number buttons are grey
        fg="white",
        bd=0,
    ).grid(row=r,column=c,padx=6,pady=6)
    c+=1
    #after 4 columns,move to next row
    if c==4:
        r+=1
        c=0
    #moves to next row after 4 buttons
    
    
#clear button
tk.Button(
    root,
    text="C",
    command=clear,
    font=("Calibri",14),
    bg="red",
    fg="white",
    bd=0,
    width=22,
    height=2,
).grid(row=r,column=c,columnspan=4,pady=8)
'''clear the calc span across all the columns'''

#event loop
root.mainloop()
'''keeps the window running, listens for users interactions'''
