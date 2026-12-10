import tkinter as tk
from pathlib import Path
from datetime import datetime

# Nastavení cest k datovým souborům ve stejné složce jako program
slozka = Path(__file__).resolve().parent
cesta_master = slozka / "master.txt"
cesta_hesla = slozka / "hesla.txt"

# Globální seznam pro uložené účty (každý účet bude slovník)
ucty = []
posun_sifry = 5


# --- ŠIFROVÁNÍ A DEŠIFROVÁNÍ TEXTU ---
def zasifruj_text(text):
    # Posune každý znak v tabulce znaků o hodnotu posun_sifry
    vysledek = ""
    for znak in text:
        kod = ord(znak) + posun_sifry
        vysledek += chr(kod)
    return vysledek


def desifruj_text(text):
    # Vrátí každý znak zpět na původní hodnotu
    vysledek = ""
    for znak in text:
        kod = ord(znak) - posun_sifry
        vysledek += chr(kod)
    return vysledek


# --- PRÁCE SE SOUBORY ---
def nacist_master_heslo():
    if not cesta_master.exists():
        return ""
    with open(cesta_master, "r", encoding="utf-8") as soubor:
        obsah = soubor.read().strip()
        if obsah == "":
            return ""
        return desifruj_text(obsah)


def ulozit_master_heslo(heslo):
    zasifrovane = zasifruj_text(heslo)
    with open(cesta_master, "w", encoding="utf-8") as soubor:
        soubor.write(zasifrovane)


def nacist_ucty():
    ucty.clear()
    if not cesta_hesla.exists():
        return

    with open(cesta_hesla, "r", encoding="utf-8") as soubor:
        for radek in soubor:
            radek = radek.strip()
            if not radek:
                continue

            casti = radek.split(";")
            if len(casti) == 6:
                ucty.append({
                    "sluzba": casti[0],
                    "uzivatel": casti[1],
                    "heslo": desifruj_text(casti[2]),
                    "kategorie": casti[3],
                    "poznamka": casti[4],
                    "datum": casti[5]
                })


def ulozit_ucty():
    with open(cesta_hesla, "w", encoding="utf-8") as soubor:
        for u in ucty:
            sifrovane_heslo = zasifruj_text(u["heslo"])
            radek = f"{u['sluzba']};{u['uzivatel']};{sifrovane_heslo};{u['kategorie']};{u['poznamka']};{u['datum']}\n"
            soubor.write(radek)


# --- HLAVNÍ OKNO APLIKACE (ZATÍM ZÁKLADNÍ KOSTRA) ---
def spustit_hlavni_okno():
    nacist_ucty()

    okno = tk.Tk()
    okno.title("Správce hesel a generátor přístupů")
    okno.geometry("950x620")

    horni_lista = tk.Frame(okno, bg="#2c3e50", height=55)
    horni_lista.pack(fill="x")

    nadpis = tk.Label(
        horni_lista,
        text="SPRÁVCE HESEL A GENERÁTOR BEZPEČNÝCH PŘÍSTUPŮ",
        font=("Arial", 13, "bold"),
        bg="#2c3e50",
        fg="white"
    )
    nadpis.pack(pady=15)

    info_label = tk.Label(
        okno,
        text=f"Úspěšně přihlášeno! Počet načtených účtů v databázi: {len(ucty)}",
        font=("Arial", 11)
    )
    info_label.pack(pady=40)

    okno.mainloop()


# --- PŘIHLAŠOVACÍ OKNO (MASTER PASSWORD) ---
def spustit_prihlaseni():
    ulozene_master = nacist_master_heslo()
    prvni_spusteni = (ulozene_master == "")
    spatne_pokusy = [0]

    prihlaseni = tk.Tk()
    prihlaseni.title("Ověření hlavního hesla")
    prihlaseni.geometry("420x320")
    prihlaseni.resizable(False, False)

    def prepnout_zobrazeni():
        if zobrazit_var.get() == 1:
            vstup_heslo.config(show="")
            if prvni_spusteni:
                vstup_potvrzeni.config(show="")
        else:
            vstup_heslo.config(show="*")
            if prvni_spusteni:
                vstup_potvrzeni.config(show="*")

    def overit_vstup():
        zadane = vstup_heslo.get()

        if zadane == "":
            stav_label.config(text="Zadej hlavní heslo!", fg="red")
            return

        if ";" in zadane:
            stav_label.config(text="Heslo nesmí obsahovat středník (;).", fg="red")
            return

        if prvni_spusteni:
            potvrzeni = vstup_potvrzeni.get()
            if len(zadane) < 4:
                stav_label.config(text="Hlavní heslo musí mít alespoň 4 znaky.", fg="red")
                return
            if zadane != potvrzeni:
                stav_label.config(text="Zadaná hesla se neshodují!", fg="red")
                return

            ulozit_master_heslo(zadane)
            prihlaseni.destroy()
            spustit_hlavni_okno()
        else:
            if zadane == ulozene_master:
                prihlaseni.destroy()
                spustit_hlavni_okno()
            else:
                spatne_pokusy[0] += 1
                stav_label.config(
                    text=f"Nesprávné hlavní heslo! (Pokus č. {spatne_pokusy[0]})",
                    fg="red"
                )
                vstup_heslo.delete(0, tk.END)

    if prvni_spusteni:
        nadpis_text = "První spuštění – nastav hlavní heslo"
        popis_text = "Tímto heslem budeš odemykat celou aplikaci:"
        tlacitko_text = "Uložit a vstoupit"
    else:
        nadpis_text = "Přihlášení do správce hesel"
        popis_text = "Zadej své hlavní heslo (Master Password):"
        tlacitko_text = "Odemknout"

    tk.Label(prihlaseni, text=nadpis_text, font=("Arial", 13, "bold")).pack(pady=(20, 5))
    tk.Label(prihlaseni, text=popis_text, font=("Arial", 10)).pack(pady=(0, 15))

    tk.Label(prihlaseni, text="Hlavní heslo:").pack()
    vstup_heslo = tk.Entry(prihlaseni, show="*", width=28, font=("Arial", 11))
    vstup_heslo.pack(pady=4)

    vstup_potvrzeni = None
    if prvni_spusteni:
        tk.Label(prihlaseni, text="Potvrzení hlavního hesla:").pack()
        vstup_potvrzeni = tk.Entry(prihlaseni, show="*", width=28, font=("Arial", 11))
        vstup_potvrzeni.pack(pady=4)

    zobrazit_var = tk.IntVar()
    tk.Checkbutton(
        prihlaseni,
        text="Zobrazit heslo",
        variable=zobrazit_var,
        command=prepnout_zobrazeni
    ).pack(pady=5)

    tk.Button(
        prihlaseni,
        text=tlacitko_text,
        command=overit_vstup,
        bg="#2980b9",
        fg="white",
        font=("Arial", 10, "bold"),
        width=20
    ).pack(pady=10)

    stav_label = tk.Label(prihlaseni, text="", font=("Arial", 9, "bold"))
    stav_label.pack()

    prihlaseni.mainloop()


# Spuštění programu
spustit_prihlaseni()