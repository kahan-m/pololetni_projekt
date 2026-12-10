import tkinter as tk
import random

def vygenerovat():
    delka_text = vstupDelka.get()

    # Kontrola prázdného pole
    if delka_text == "":
        vysledek.config(text="Zadej délku hesla!", fg="red")
        return

    delka = int(delka_text)
    if delka < 4 or delka > 30:
        vysledek.config(text="Zadej délku od 4 do 30 znaků.", fg="red")
        return

    # Základní sada znaků (malá a velká písmena)
    znaky = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Přidání dalších znaků podle zaškrtnutých políček
    if cisla.get() == 1:
        znaky += "0123456789"
    if specialni.get() == 1:
        znaky += "!@#$%&*?"

    # Složení hesla po jednom náhodném znaku
    heslo = ""
    for i in range(delka):
        heslo += random.choice(znaky)

    vysledek.config(text="Heslo: " + heslo, fg="green")


okno = tk.Tk()
okno.title("Generátor hesel")
okno.geometry("400x300")

tk.Label(okno, text="Generátor bezpečných hesel", font=("Arial", 13, "bold")).pack(pady=10)

tk.Label(okno, text="Délka hesla (např. 12):").pack()
vstupDelka = tk.Entry(okno)
vstupDelka.pack()

cisla = tk.IntVar()
specialni = tk.IntVar()

tk.Checkbutton(okno, text="Zahrnout čísla (0-9)", variable=cisla).pack()
tk.Checkbutton(okno, text="Zahrnout speciální znaky (!@#$...)", variable=specialni).pack()

tk.Button(okno, text="Vygenerovat heslo", command=vygenerovat).pack(pady=15)

vysledek = tk.Label(okno, text="", font=("Arial", 11, "bold"))
vysledek.pack()

okno.mainloop()

