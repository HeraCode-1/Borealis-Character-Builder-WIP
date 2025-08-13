from tkinter import *
from tkinter import ttk
from tkinter import filedialog

window = Tk()

notebook = ttk.Notebook(window)

#window.config(background="#161616")
window.geometry("421x421")
window.title("Borealis")

#grid definition 
#window.columnconfigure((0,1,2), weight = 1, uniform = 'a')
#window.columnconfigure(3, weight = 2, uniform = 'a')
#window.rowconfigure(0, weight = 1, uniform = 'a')
#window.rowconfigure(1, weight = 1, uniform = 'a')
#window.rowconfigure(2, weight = 1, uniform = 'a')
#window.rowconfigure(3, weight = 3, uniform = 'a')

#below is the code for the tab buttons

my_notebook = ttk.Notebook

tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)
tab4 = ttk.Frame(notebook)
tab5 = ttk.Frame(notebook)
tab6 = ttk.Frame(notebook)

notebook.add(tab1,text ="START")

#button1_NewCharacter = ttk.Button(tab1,text = 'NEW CHARACTER')
#button1_NewCharacter.config(activeforeground='#cccccc')
#button1_NewCharacter.grid(row=9,column=0)
button2_CharacterCollection= ttk.Button(tab1,text = 'CHARACTER COLLECTION')
button3_Sources= ttk.Button(tab1,text = 'SOURCES')
button4_AddContent= ttk.Button(tab1,text = 'ADDITIONAL CONTENT')

button2_CharacterCollection.grid(row=2,column=0)
button3_Sources.grid(row=2,column=1)
button4_AddContent.grid(row=2,column=2)

label = Label(tab1,text='Welcome to Borealis')
label.grid(row=3,column=0)

notebook.add(tab2,text ="BUILD")

button4_Race= ttk.Button(tab2,text = 'RACE')
#frame_Race = Frame()


button5_Class= ttk.Button(tab2,text = 'Class')
button6_Background= ttk.Button(tab2,text = 'BACKGROUND')
button7_AbilityScores= ttk.Button(tab2,text = 'ABILITY SCORES')
button8_Languages= ttk.Button(tab2,text = 'LANGUAGES')
button9_Proficiencies= ttk.Button(tab2,text = 'PROFICIENCIES')
button10_Feats= ttk.Button(tab2,text = 'FEATS')



button4_Race.grid(row=2,column=1)
button5_Class.grid(row=2,column=2)
button6_Background.grid(row=2,column=3)
button7_AbilityScores.grid(row=2,column=4)
button8_Languages.grid(row=2,column=5)
button9_Proficiencies.grid(row=2,column=6)
button10_Feats.grid(row=2,column=7)


notebook.add(tab3,text ="MAGIC")

magiclistbox = Listbox(tab3)
magiclistbox.grid(row=0,column=0)

notebook.add(tab4,text ="EQUIPMENT")
notebook.add(tab5,text ="MANAGE")
notebook.add(tab6,text ="CHARACTER SHEET")
notebook.pack(side='top', fill = 'x',pady=10)

#tab7 = ttk.Frame(notebook)
#tab8 = ttk.Frame(notebook)
#tab9 = ttk.Frame(notebook)
#notebook.add(tab7,text ="CHARACTER COLLECTION")
#notebook.add(tab8,text ="SOURCES")
#notebook.add(tab9,text ="ADDITIONAL CONTENT")
#notebook.pack(side='left', fill = 'x',pady=20)

#below is the the code for the "new character" button

#button = Button(tab1,text='NEW CHARACTER')
#button.config(font=('Arial',25))
#button.config(bg="#161616")
#button.grid(row=3,column=3)

menubar = Menu(window)
window.config(menu=menubar)

fileMenu = Menu(menubar,tearoff=0)
menubar.add_cascade(label="File",menu=fileMenu)

helpMenu = Menu(menubar,tearoff=0)
menubar.add_cascade(label="Help",menu=helpMenu)

#end menubar section


window.mainloop()