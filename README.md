# Královský Trezor & Sofistikovaný Strážce Digitálních Tajemství

> *„Kde obyčejní smrtelníci lepí hesla na okraj monitoru, tam nastupuje tato digitální pevnost.“*

Vítejte v oficiální dokumentaci k vysoce sofistikovanému softwarovému dílu napsanému v jazyce **Python** s grafickým rozhraním **Tkinter**. Tento systém byl navržen s nejvyšší péčí tak, aby Vaší Výsosti – a každému náročnému uživateli – poskytl nekompromisní ochranu přihlašovacích údajů, generování neprůstřelných hesel a pravidelný královský audit bezpečnosti.

---

## Pilíře této digitální pevnosti (Hlavní funkce)

* **Královská pečeť (`master.txt`):** Bez znalosti hlavního hesla se brány aplikace ani nepohnou. Při první audienci si systém vyžádá nastavení nového hlavního klíče, který následně střeží vstup do celého impéria.
* **Kompletní správa identit (CRUD):** Přehledný levý seznam uložených služeb (`Listbox`) v dokonalé harmonii s pravým formulářem (`Entry`) umožňuje záznamy ušlechtile přidávat, upravovat i nenávratně mazat. Nechybí ani taktické tlačítko pro okamžité odhalení či zahalení hesla před zraky zvědavců.
* **Nekompromisní inkvizice vstupů:** Systém bděle střeží čistotu databáze. Prázdná pole jsou okamžitě vykázána, duplicitní služby nepřípustné a znak středníku (`;`) je prohlášen za *persona non grata*, neboť drží pohromadě samotnou strukturu našich datových záznamů.
* **Sofistikované šifrování posunem znaků:** Veškerá data jsou prostřednictvím moderního modulu `pathlib.Path` ukládána do souboru `hesla.txt` (odděleného pomocí `split(";")`) a chráněna osvědčenou kryptografickou metodou posunu znaků. Náhodný vetřelec tak spatří pouze shluk záhadných symbolů.
* **Taktické vyhledávání a filtrace:** Blesková lokalizace jakéhokoli účtu podle názvu služby či e-mailu a chirurgicky přesné filtrování kategorií pomocí zaškrtávacích prvků (`Checkbutton`).
* **Alchymistický generátor hesel:** Využívá sílu modulu `random` a poctivých cyklů `for` a `while` k ukutí hesel tak komplexních, že by zlomila i superpočítač. Součástí je barevný barometr síly hesla pracující v reálném čase.
* **Velký bezpečnostní audit (`audit_hesel.txt`):** Hloubková inspekce celého království hesel. Spočítá poměr silných a slabých hesel, odhalí líné recyklování stejných přístupů napříč službami, prověří stáří hesel přes knihovnu `datetime` (protože heslo z dob krále Klacka už nemá na trůnu co dělat) a vyhotoví oficiální report.

---

## Technologický arzenál

Tento program je postaven výhradně na čistých, ušlechtilých standardních knihovnách jazyka **Python 3** – nevyžaduje žádné externí berličky ani balíčky třetích stran:
