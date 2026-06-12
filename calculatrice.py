import tkinter as tk

root = tk.Tk()
root.title('Ma calculatrice')
root.geometry('400x500')
root.configure(bg="#f5f5f5")
root.resizable( True, True)

def cliquer(valeur):
    label.insert(tk.END, valeur)

def calculer():
    try:
        expression = label.get().lstrip("0") or "0"
        resultat = eval(expression)
        label.delete(0, tk.END)
        label.insert(0, resultat)
    except:
        label.delete(0, tk.END)
        label.insert(0, "Erreur")
def clear():
    label.delete(0, tk.END)

 
label = tk.Entry(
    root,
    font=("Helvetica", 24),
    bd=1,
    relief="flat",
    justify="right",
    bg="#ffffff",
    fg="#333333"
)
label.pack(fill="x", padx=20, pady=30, ipady=15)

 
frame = tk.Frame(root, bg="#000000")
frame.pack(padx=20)


style_chiffre = {"font": ("Helvetica", 16), "bg": "#ffffff", "fg": "#333333", "bd": 0, "relief": "flat", "width": 5, "height": 2, "cursor": "hand2"}
style_operateur = {"font": ("Helvetica", 16), "bg": "#e0e0e0", "fg": "#333333", "bd": 0, "relief": "flat", "width": 5, "height": 2, "cursor": "hand2"}
style_egal = {"font": ("Helvetica", 16), "bg": "#333333", "fg": "#ffffff", "bd": 0, "relief": "flat", "height": 2, "cursor": "hand2"}
style_clear = {"font": ("Helvetica", 16), "bg": "#ff5f5f", "fg": "#ffffff", "bd": 0, "relief": "flat", "width": 5, "height": 2, "cursor": "hand2"}


btn1 = tk.Button(frame, text="1", command=lambda: cliquer("1"), **style_chiffre)
btn1.grid(row=0, column=0, padx=5, pady=5)
btn2 = tk.Button(frame, text="2", command=lambda: cliquer("2"), **style_chiffre)
btn2.grid(row=0, column=1, padx=5, pady=5)
btn3 = tk.Button(frame, text="3", command=lambda: cliquer("3"), **style_chiffre)
btn3.grid(row=0, column=2, padx=5, pady=5)

btn4 = tk.Button(frame, text="4", command=lambda: cliquer("4"), **style_chiffre)
btn4.grid(row=1, column=0, padx=5, pady=5)
btn5 = tk.Button(frame, text="5", command=lambda: cliquer("5"), **style_chiffre)
btn5.grid(row=1, column=1, padx=5, pady=5)
btn6 = tk.Button(frame, text="6", command=lambda: cliquer("6"), **style_chiffre)
btn6.grid(row=1, column=2, padx=5, pady=5)

btn7 = tk.Button(frame, text="7", command=lambda: cliquer("7"), **style_chiffre)
btn7.grid(row=2, column=0, padx=5, pady=5)
btn8 = tk.Button(frame, text="8", command=lambda: cliquer("8"), **style_chiffre)
btn8.grid(row=2, column=1, padx=5, pady=5)
btn9 = tk.Button(frame, text="9", command=lambda: cliquer("9"), **style_chiffre)
btn9.grid(row=2, column=2, padx=5, pady=5)

btn0 = tk.Button(frame, text="0", command=lambda: cliquer("0"), **style_chiffre)
btn0.grid(row=3, column=0, columnspan=3, padx=5, pady=5, sticky="we")


btn_add = tk.Button(frame, text="+", command=lambda: cliquer("+"), **style_operateur)
btn_add.grid(row=0, column=3, padx=5, pady=5)
btn_sub = tk.Button(frame, text="-", command=lambda: cliquer("-"), **style_operateur)
btn_sub.grid(row=1, column=3, padx=5, pady=5)
btn_mul = tk.Button(frame, text="*", command=lambda: cliquer("*"), **style_operateur)
btn_mul.grid(row=2, column=3, padx=5, pady=5)
btn_div = tk.Button(frame, text="/", command=lambda: cliquer("/"), **style_operateur)
btn_div.grid(row=3, column=3, padx=5, pady=5)


btn_clear = tk.Button(frame, text="C", command=clear, **style_clear)
btn_clear.grid(row=4, column=0, padx=5, pady=5)
btn_egal = tk.Button(frame, text="=", command=calculer, **style_egal)
btn_egal.grid(row=4, column=1, columnspan=3, padx=5, pady=5, sticky="we")

root.mainloop()