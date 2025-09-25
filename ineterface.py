import tkinter
#ouverture de fenetre
fenetre = tkinter.Tk()
fenetre.title("window")

#contenues
label = tkinter.Label(fenetre, text = "Manou hoe maditra")
label.pack()
label1 = tkinter.Label(fenetre, text = "hoy i Hasina")
label1.pack()

#mot de passe
nom= tkinter.StringVar()
nom = tkinter.Entry(fenetre, textvariable = nom)
nom.pack()

#boutton
def click():
    print("Nom: "+nom.get())
    
btn = tkinter.Button(fenetre, text= "Connecter", command = click)
btn.grid(row=0, column=0)
btn1 = tkinter.Button(fenetre, text= "Quitter", command = click)
btn1.grid(row=0, column=1)

#fermeture de fenetre
fenetre.mainloop() #boucle principale