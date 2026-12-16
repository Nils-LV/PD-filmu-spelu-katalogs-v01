# Importējam tkinter bibliotēku grafiskā loga (GUI) izveidei un saīsinām tās nosaukumu uz "tk"
import tkinter as tk
# No tkinter atsevišķi importējam messagebox moduli uznirstošo kļūdu un paziņojumu logu rādīšanai
from tkinter import messagebox
# Importējam random moduli, lai varētu nejauši izvēlēties vienu plānoto filmu vai spēli
import random

# Sākotnējie dati: saraksts (list), kurā katrs elements ir vārdnīca (dictionary) ar informāciju par filmu vai spēli
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Atļauto vērtību saraksti drošības pārbaudei (3. pārbaude)
ATLAUTIE_TIPI = ["Filma", "Spēle"]
ATLAUTIE_STATUSA_VEIDI = ["Pabeigts", "Plānots"]

# Funkcija, kas pārzīmē sarakstu ekrānā katru reizi, kad tajā ir kādas izmaiņas
def atjaunot_sarakstu():
    # Izdzēšam visu esošo tekstu saraksta logā no sākuma (0) līdz beigām (tk.END), lai ieraksti nedublētos
    saraksta_logs.delete(0, tk.END)
    
    # Ejot cauri sarakstam "katalogs", enumerate(..., start=1) katram ierakstam piešķir kārtas numuru (nr)
    for nr, ieraksts in enumerate(katalogs, start=1):
        # Saliekam kopā vienu teksta rindiņu ar visiem datiem par konkrēto filmu/spēli
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        # Ievietojam izveidoto teksta rindiņu saraksta loga beigās
        saraksta_logs.insert(tk.END, teksts)

# Funkcija, kas nostrādā, kad lietotājs nospiež pogu "Pievienot katalogam"
def pievienot_ierakstu():
    # Nolasām lietotāja ievadītos datus; .strip() noņem liekās atstarpes sākumā un beigās
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()                      # Nolasām izvēlēto vērtību no "Tips" izvēlnes
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = statuss_var.get()                   # Nolasām izvēlēto vērtību no "Statuss" izvēlnes

    # --- 1. PĀRBAUDE: Tukši teksta lauki ---
    # Pārbaudām, vai pēc atstarpju noņemšanas (.strip()) nosaukums vai žanrs ir palicis pilnīgi tukšs ("")
    if n == "" or z == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši vai saturēt tikai atstarpes!")
        return

    # --- 2. PĀRBAUDE: Vērtējuma tips un robežas (0 līdz 10) ---
    # Izmantojam try / except ValueError, lai programma neapstātos ar kļūdu, ja ievadīts vārds (piem., "desmit")
    try:
        v = int(v_teksts)                   # Mēģinām pārvērst ievadīto tekstu par veselu skaitli
        # Pārbaudām, vai skaitlis atrodas atļautajās robežās no 0 līdz 10 (ieskaitot)
        if not (0 <= v <= 10):
            raise ValueError              # Ja nav, izsaucam kļūdu, lai pārietu uz except bloku
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim robežās no 0 līdz 10!")
        return

    # --- 3. PĀRBAUDE: Atļautās vērtības (Tips un Statuss) ---
    if t not in ATLAUTIE_TIPI or s not in ATLAUTIE_STATUSA_VEIDI:
        messagebox.showerror("Kļūda", "Izvēlēts neatļauts tips vai statuss!")
        return

    # Ja visas pārbaudes ir veiksmīgi izietas, pievienojam jauno ierakstu sarakstam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Notīrām visus ievades laukus, lai būtu ērti rakstīt nākamo ierakstu
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")                   # Atgriežam "Tips" izvēlni uz noklusējuma vērtību
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")             # Atgriežam "Statuss" izvēlni uz noklusējuma vērtību
    
    # Atjaunojam sarakstu uz ekrāna un parādām veiksmes paziņojumu
    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"'{n}' ir pievienots katalogam!")

# Funkcija izvēlētā ieraksta dzēšanai
def dzest_izveleto():
    # curselection() atgriež sarakstu ar iezīmēto rindu indeksiem
    izveletais = saraksta_logs.curselection()
    
    # Pārbaudām, vai lietotājs vispār ir iezīmējis kādu ierakstu pirms dzēšanas
    if not izveletais:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā izvēlies ierakstu, kuru vēlies dzēst!")
        return
    
    # Paņemam pirmo iezīmēto indeksu un izdzēšam attiecīgo elementu no kataloga
    indekss = izveletais[0]
    dzestais_nosaukums = katalogs[indekss]["nosaukums"]
    katalogs.pop(indekss)
    
    # Atjaunojam sarakstu ekrānā un paziņojam par dzēšanu
    atjaunot_sarakstu()
    messagebox.showinfo("Dzēsts", f"Ieraksts '{dzestais_nosaukums}' tika izdzēsts.")

# --- JAUNĀ FUNKCIJA: 1. "Ko skatīties / spēlēt šovakar?" ---
def ko_skatities_sovakar():
    # Izfiltrējam no kataloga tikai tos ierakstus, kuru statuss ir "Plānots"
    planotie = [ieraksts for ieraksts in katalogs if ieraksts["statuss"] == "Plānots"]
    
    # OBLIGĀTAIS ROBEŽGADĪJUMS: Pārbaudām, vai plānoto saraksts nav tukšs
    # Ja saraksts ir tukšs, random.choice() izmestu IndexError kļūdu, tāpēc laicīgi to novēršam
    if not planotie:
        messagebox.showinfo(
            "Nav plānotu ierakstu", 
            "Tavā plānoto sarakstā šobrīd nav nevienas filmas vai spēles!\nPievieno kādu ierakstu ar statusu 'Plānots'."
        )
        return
    
    # Ar random.choice() nejauši izvēlamies vienu ierakstu no plānoto saraksta
    izvele = random.choice(planotie)
    
    # Parādām draudzīgu ieteikuma paziņojumu uznirstošajā logā
    messagebox.showinfo(
        "Šovakara ieteikums 🎲", 
        f"Šovakar iesakām izbaudīt:\n\n"
        f"🎬 {izvele['nosaukums']}\n"
        f"Tips: {izvele['tips']} | Žanrs: {izvele['zanrs']}"
    )

# =====================================================================
# GRAFISKĀ INTERFEISA (LOGA UN ELEMENTU) IZVEIDE
# =====================================================================

# Izveidojam galveno programmas logu
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.4")
logs.geometry("600x570")
logs.configure(bg="#2b2d42")  # Tumši zils fons

# Galvenais virsraksts
virsraksts = tk.Label(
    logs, 
    text="🎬 Mans filmu un spēļu katalogs 🎮", 
    font=("Arial", 16, "bold"),
    bg="#2b2d42", 
    fg="#edf2f4"
)
virsraksts.pack(pady=(15, 10))

# --- 1. BLOKS: Saraksta rāmis (Frame) ---
saraksta_ramis = tk.Frame(logs, bg="#2b2d42")
saraksta_ramis.pack(pady=5, padx=20)

# Listbox saraksta attēlošanai
saraksta_logs = tk.Listbox(
    saraksta_ramis, 
    width=70, 
    height=9, 
    font=("Consolas", 10),
    bg="#edf2f4", 
    fg="#1d1e2c",
    selectbackground="#8d99ae"
)
saraksta_logs.pack()

# --- 2. BLOKS: Ievades formas rāmis (LabelFrame ar .grid() režģi) ---
ievades_ramis = tk.LabelFrame(
    logs, 
    text=" Pievienot jaunu ierakstu ", 
    font=("Arial", 11, "bold"),
    bg="#8d99ae", 
    fg="#1d1e2c",
    padx=20, 
    pady=15
)
ievades_ramis.pack(pady=15, padx=20, fill="x")

# 0. rinda: Nosaukums
tk.Label(ievades_ramis, text="Nosaukums:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=4)
ievade_nosaukums = tk.Entry(ievades_ramis, width=32, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=10, pady=4)

# 1. rinda: Tips (OptionMenu)
tk.Label(ievades_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=4)
tips_var = tk.StringVar(value="Filma")
izvelne_tips = tk.OptionMenu(ievades_ramis, tips_var, *ATLAUTIE_TIPI)
izvelne_tips.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_tips.grid(row=1, column=1, sticky="w", padx=10, pady=4)

# 2. rinda: Žanrs
tk.Label(ievades_ramis, text="Žanrs:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="w", pady=4)
ievade_zanrs = tk.Entry(ievades_ramis, width=32, font=("Arial", 10))
ievade_zanrs.grid(row=2, column=1, sticky="w", padx=10, pady=4)

# 3. rinda: Vērtējums
tk.Label(ievades_ramis, text="Vērtējums (0-10):", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="w", pady=4)
ievade_vertejums = tk.Entry(ievades_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=3, column=1, sticky="w", padx=10, pady=4)

# 4. rinda: Statuss (OptionMenu)
tk.Label(ievades_ramis, text="Statuss:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=4, column=0, sticky="w", pady=4)
statuss_var = tk.StringVar(value="Pabeigts")
izvelne_statuss = tk.OptionMenu(ievades_ramis, statuss_var, *ATLAUTIE_STATUSA_VEIDI)
izvelne_statuss.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_statuss.grid(row=4, column=1, sticky="w", padx=10, pady=4)

# --- 3. BLOKS: Pogu rāmis ---
pogu_ramis = tk.Frame(logs, bg="#2b2d42")
pogu_ramis.pack(pady=5)

# Poga ieraksta pievienošanai
poga_pievienot = tk.Button(
    pogu_ramis, 
    text="Pievienot", 
    command=pievienot_ierakstu,
    font=("Arial", 10, "bold"),
    bg="#2a9d8f",                           # Zaļgana krāsa
    fg="white",
    activebackground="#21867a",
    activeforeground="white",
    padx=12, 
    pady=6,
    cursor="hand2"
)
poga_pievienot.pack(side="left", padx=6)

# Jaunā poga nejaušai plānotā ieraksta izvēlei
poga_sovakar = tk.Button(
    pogu_ramis, 
    text="🎲 Ko skatīties / spēlēt šovakar?", 
    command=ko_skatities_sovakar,           # Izsauc mūsu jauno funkciju
    font=("Arial", 10, "bold"),
    bg="#f4a261",                           # Oranža/dzeltena akcenta krāsa
    fg="#1d1e2c",
    activebackground="#e76f51",
    activeforeground="white",
    padx=12, 
    pady=6,
    cursor="hand2"
)
poga_sovakar.pack(side="left", padx=6)

# Poga izvēlētā ieraksta dzēšanai
poga_dzest = tk.Button(
    pogu_ramis, 
    text="Dzēst izvēlēto", 
    command=dzest_izveleto,
    font=("Arial", 10, "bold"),
    bg="#ef233c",                           # Sarkana krāsa
    fg="white",
    activebackground="#d90429",
    activeforeground="white",
    padx=12, 
    pady=6,
    cursor="hand2"
)
poga_dzest.pack(side="left", padx=6)

# Pirmo reizi aizpildām sarakstu pie programmas palaišanas
atjaunot_sarakstu()

# Palaižam galveno notikumu ciklu
logs.mainloop()