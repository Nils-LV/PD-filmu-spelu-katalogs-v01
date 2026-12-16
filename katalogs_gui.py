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

# Atļauto vērtību saraksti drošības pārbaudei
ATLAUTIE_TIPI = ["Filma", "Spēle"]
ATLAUTIE_STATUSA_VEIDI = ["Pabeigts", "Plānots"]

# Funkcija, kas pārzīmē sarakstu ekrānā, ņemot vērā izvēlēto filtru un meklēšanas tekstu
def atjaunot_sarakstu():
    # Izdzēšam visu esošo tekstu saraksta logā no sākuma (0) līdz beigām (tk.END)
    saraksta_logs.delete(0, tk.END)
    
    # Nolasām filtra izvēlnes vērtību ("Visi", "Filma" vai "Spēle")
    izveletais_tips = filtra_tips_var.get()
    # Nolasām meklēšanas laukā ierakstīto tekstu, noņemam atstarpes un pārvēršam mazajos burtos (.lower())
    meklesanas_teksts = ievade_meklet.get().strip().lower()
    
    # Izveidojam tukšu sarakstu, kurā krāsim tikai filtram un meklēšanai atbilstošos ierakstus
    atbilstosie_ieraksti = []
    
    # Ejot cauri visam katalogam, pārbaudām katru filmu/spēli
    for ieraksts in katalogs:
        # 1. Pārbaudām tipu: der, ja izvēlēts "Visi" VAI ieraksta tips sakrīt ar izvēlēto
        tips_atbilst = (izveletais_tips == "Visi") or (ieraksts["tips"] == izveletais_tips)
        
        # 2. Pārbaudām meklēšanas tekstu (izmantojam .lower() un "in", lai meklēšana būtu nejutīga pret lielajiem/mazajiem burtiem)
        teksts_atbilst = (
            meklesanas_teksts in ieraksts["nosaukums"].lower() or 
            meklesanas_teksts in ieraksts["zanrs"].lower()
        )
        
        # Ja abi nosacījumi izpildās, pievienojam ierakstu atlases sarakstam
        if tips_atbilst and teksts_atbilst:
            atbilstosie_ieraksti.append(ieraksts)
            
    # OBLIGĀTAIS ROBEŽGADĪJUMS: Ja pēc izvēlētā filtra nekas netika atrasts, parādām ziņu, nevis tukšu ekrānu
    if not atbilstosie_ieraksti:
        saraksta_logs.insert(tk.END, "Nekas netika atrasts")
        return  # Pārtraucam funkciju, lai tālāk nekas netiktu zīmēts

    # Ja ir atrasti ieraksti, izvadām tos sarakstā ar kārtas numuriem
    for nr, ieraksts in enumerate(atbilstosie_ieraksti, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        saraksta_logs.insert(tk.END, teksts)

# Palīgfunkcija, kas notīra meklēšanas un filtra laukus, lai atkal rādītu visus ierakstus
def notirit_filtru():
    filtra_tips_var.set("Visi")             # Atgriežam filtra izvēlni uz "Visi"
    ievade_meklet.delete(0, tk.END)         # Iztīrām meklēšanas lodziņu
    atjaunot_sarakstu()                     # Pārzīmējam pilno sarakstu

# Funkcija, kas nostrādā, kad lietotājs nospiež pogu "Pievienot"
def pievienot_ierakstu():
    # Nolasām lietotāja ievadītos datus; .strip() noņem liekās atstarpes sākumā un beigās
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = statuss_var.get()

    # 1. PĀRBAUDE: Tukši teksta lauki
    if n == "" or z == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši vai saturēt tikai atstarpes!")
        return

    # 2. PĀRBAUDE: Vērtējuma tips un robežas (0 līdz 10)
    try:
        v = int(v_teksts)
        if not (0 <= v <= 10):
            raise ValueError
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim robežās no 0 līdz 10!")
        return

    # 3. PĀRBAUDE: Atļautās vērtības (Tips un Statuss)
    if t not in ATLAUTIE_TIPI or s not in ATLAUTIE_STATUSA_VEIDI:
        messagebox.showerror("Kļūda", "Izvēlēts neatļauts tips vai statuss!")
        return

    # Pievienojam jauno ierakstu katalogam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Notīrām ievades laukus
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")
    
    # Atjaunojam sarakstu un parādām paziņojumu
    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"'{n}' ir pievienots katalogam!")

# Funkcija izvēlētā ieraksta dzēšanai
def dzest_izveleto():
    izveletais = saraksta_logs.curselection()
    
    # Pārbaudām, vai lietotājs ir iezīmējis kādu rindu
    if not izveletais:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā izvēlies ierakstu, kuru vēlies dzēst!")
        return
    
    # Nolasām iezīmētās rindas tekstu, lai pārbaudītu, vai tā nav ziņa "Nekas netika atrasts"
    izveletais_teksts = saraksta_logs.get(izveletais[0])
    if izveletais_teksts == "Nekas netika atrasts":
        return

    # Atrodam īsto ierakstu katalogā pēc nosaukuma (noderīgi, ja saraksts tobrīd ir nofiltrēts)
    # Teksts izskatās šādi: "1. Interstellar (Filma) | ...", tāpēc atdalām nosaukumu
    bez_numura = izveletais_teksts.split(". ", 1)[1]
    nosaukums_dzesanai = bez_numura.split(" (")[0]
    
    # Izdzēšam atrasto ierakstu no galvenā saraksta
    for i, ieraksts in enumerate(katalogs):
        if ieraksts["nosaukums"] == nosaukums_dzesanai:
            katalogs.pop(i)
            break
    
    atjaunot_sarakstu()
    messagebox.showinfo("Dzēsts", f"Ieraksts '{nosaukums_dzesanai}' tika izdzēsts.")

# 1. IZVĒLES FUNKCIJA: "Ko skatīties / spēlēt šovakar?"
def ko_skatities_sovakar():
    # Izfiltrējam tikai tos ierakstus, kuru statuss ir "Plānots"
    planotie = [ieraksts for ieraksts in katalogs if ieraksts["statuss"] == "Plānots"]
    
    # Robežgadījums: ja nav neviena plānota ieraksta, rādām paziņojumu un nepieļaujam IndexError
    if not planotie:
        messagebox.showinfo(
            "Nav plānotu ierakstu", 
            "Tavā plānoto sarakstā šobrīd nav nevienas filmas vai spēles!\nPievieno kādu ierakstu ar statusu 'Plānots'."
        )
        return
    
    # Nejauši izvēlamies vienu ierakstu no plānoto saraksta
    izvele = random.choice(planotie)
    
    messagebox.showinfo(
        "Šovakara ieteikums 🎲", 
        f"Šovakar iesakām izbaudīt:\n\n"
        f"🎬 {izvele['nosaukums']}\n"
        f"Tips: {izvele['tips']} | Žanrs: {izvele['zanrs']}"
    )

# =====================================================================
# GRAFISKĀ INTERFEISA (LOGA UN ELEMENTU) IZVEIDE
# =====================================================================

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.5")
logs.geometry("620x630")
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

# --- JAUNAIS BLOKS: Meklēšanas un filtrēšanas rāmis ---
filtra_ramis = tk.LabelFrame(
    logs,
    text=" 🔍 Meklēšana un filtrēšana ",
    font=("Arial", 10, "bold"),
    bg="#8d99ae",
    fg="#1d1e2c",
    padx=12,
    pady=8
)
filtra_ramis.pack(pady=5, padx=20, fill="x")

# Filtrs pēc tipa (Visi / Filma / Spēle)
tk.Label(filtra_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))
filtra_tips_var = tk.StringVar(value="Visi")
# command=lambda _: atjaunot_sarakstu() automātiski atjauno sarakstu tiklīdz nomaina izvēlni
izvelne_filtrs = tk.OptionMenu(filtra_ramis, filtra_tips_var, "Visi", "Filma", "Spēle", command=lambda _: atjaunot_sarakstu())
izvelne_filtrs.config(width=7, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0, font=("Arial", 9))
izvelne_filtrs.pack(side="left", padx=(0, 12))

# Meklēšanas ievades lauks (pēc nosaukuma vai žanra daļas)
tk.Label(filtra_ramis, text="Meklēt:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))
ievade_meklet = tk.Entry(filtra_ramis, width=22, font=("Arial", 10))
ievade_meklet.pack(side="left", padx=(0, 8))
# Saistām taustiņa atlaišanas notikumu (<KeyRelease>), lai saraksts filtrētos uzreiz rakstīšanas laikā!
ievade_meklet.bind("<KeyRelease>", lambda event: atjaunot_sarakstu())

# Poga filtra notīrīšanai
poga_notirit = tk.Button(
    filtra_ramis,
    text="Notīrīt",
    command=notirit_filtru,
    font=("Arial", 9, "bold"),
    bg="#2b2d42",
    fg="white",
    padx=8,
    pady=2,
    cursor="hand2"
)
poga_notirit.pack(side="left")

# --- 1. BLOKS: Saraksta rāmis (Frame) ---
saraksta_ramis = tk.Frame(logs, bg="#2b2d42")
saraksta_ramis.pack(pady=8, padx=20)

# Listbox saraksta attēlošanai
saraksta_logs = tk.Listbox(
    saraksta_ramis, 
    width=72, 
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
    pady=12
)
ievades_ramis.pack(pady=10, padx=20, fill="x")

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
pogu_ramis.pack(pady=8)

# Poga ieraksta pievienošanai
poga_pievienot = tk.Button(
    pogu_ramis, 
    text="Pievienot", 
    command=pievienot_ierakstu,
    font=("Arial", 10, "bold"),
    bg="#2a9d8f",
    fg="white",
    activebackground="#21867a",
    activeforeground="white",
    padx=12, 
    pady=6,
    cursor="hand2"
)
poga_pievienot.pack(side="left", padx=6)

# Poga nejaušai plānotā ieraksta izvēlei
poga_sovakar = tk.Button(
    pogu_ramis, 
    text="🎲 Ko skatīties / spēlēt šovakar?", 
    command=ko_skatities_sovakar,
    font=("Arial", 10, "bold"),
    bg="#f4a261",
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
    bg="#ef233c",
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