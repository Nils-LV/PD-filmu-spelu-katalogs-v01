# ==============================================================================
# 1. SADAĻA: BIBLIOTĒKU IMPORTĒŠANA
# ==============================================================================
import tkinter as tk                     # Galvenā bibliotēka grafiskā loga (GUI) izveidei
from tkinter import messagebox           # Modulis uznirstošo kļūdu un paziņojumu logu rādīšanai
import random                            # Modulis nejaušas izvēles veikšanai ("Ko skatīties šovakar?")


# ==============================================================================
# 2. SADAĻA: SĀKOTNĒJIE DATI UN KONSTANTES
# ==============================================================================
# Saraksts (list), kurā katrs elements ir vārdnīca (dict) ar datiem par vienu filmu vai spēli
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Atļautās vērtības izvēlnēm un datu pārbaudei
ATLAUTIE_TIPI = ["Filma", "Spēle"]
ATLAUTIE_STATUSA_VEIDI = ["Pabeigts", "Plānots"]


# ==============================================================================
# 3. SADAĻA: PROGRAMMAS LOĢIKA UN FUNKCIJAS
# ==============================================================================

# --- 3.1. Saraksta atjaunošana un filtrēšana ---
def atjaunot_sarakstu():
    # Notīrām iepriekšējo sarakstu ekrānā no sākuma (0) līdz beigām (tk.END)
    saraksta_logs.delete(0, tk.END)
    
    # Nolasām filtra izvēlni ("Visi", "Filma", "Spēle") un meklēšanas tekstu mazajos burtos
    izveletais_tips = filtra_tips_var.get()
    meklesanas_teksts = ievade_meklet.get().strip().lower()
    
    atbilstosie_ieraksti = []
    
    # Ejam cauri visiem ierakstiem un pārbaudām, vai tie atbilst filtram un meklētajam vārdam
    for ieraksts in katalogs:
        tips_atbilst = (izveletais_tips == "Visi") or (ieraksts["tips"] == izveletais_tips)
        teksts_atbilst = (
            meklesanas_teksts in ieraksts["nosaukums"].lower() or 
            meklesanas_teksts in ieraksts["zanrs"].lower()
        )
        
        if tips_atbilst and teksts_atbilst:
            atbilstosie_ieraksti.append(ieraksts)
            
    # ROBEŽGADĪJUMS (Meklēšana): Ja nekas netiek atrasts, parādām ziņu, nevis tukšu ekrānu
    if not atbilstosie_ieraksti:
        saraksta_logs.insert(tk.END, "Nekas netika atrasts")
        return

    # Izvadām atrastos ierakstus sarakstā ar kārtas numuriem (1., 2., 3. ...)
    for nr, ieraksts in enumerate(atbilstosie_ieraksti, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        saraksta_logs.insert(tk.END, teksts)


def notirit_filtru():
    # Atgriežam filtrus sākuma stāvoklī un parādām pilno sarakstu
    filtra_tips_var.set("Visi")
    ievade_meklet.delete(0, tk.END)
    atjaunot_sarakstu()


# --- 3.2. Jauna ieraksta pievienošana (ar datu pārbaudēm) ---
def pievienot_ierakstu():
    # Nolasām ievadītos datus; .strip() noņem liekās atstarpes sākumā un beigās
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = statuss_var.get()

    # 1. PĀRBAUDE: Nosaukums un žanrs nedrīkst būt tukši
    if n == "" or z == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return

    # 2. PĀRBAUDE: Vērtējumam jābūt veselam skaitlim no 0 līdz 10
    try:
        v = int(v_teksts)
        if not (0 <= v <= 10):
            raise ValueError
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
        return

    # 3. PĀRBAUDE: Tips un statuss atbilst atļautajām vērtībām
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
    
    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"'{n}' ir pievienots katalogam!")


# --- 3.3. Izvēlētā ieraksta dzēšana ---
def dzest_izveleto():
    izveletais = saraksta_logs.curselection()
    
    # 4. PĀRBAUDE: Vai lietotājs vispār ir iezīmējis kādu rindu sarakstā
    if not izveletais:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā izvēlies ierakstu, kuru vēlies dzēst!")
        return
    
    izveletais_teksts = saraksta_logs.get(izveletais[0])
    if izveletais_teksts == "Nekas netika atrasts":
        return

    # Atrodam nosaukumu no rindas teksta ("1. Interstellar (Filma)...") un izdzēšam no kataloga
    bez_numura = izveletais_teksts.split(". ", 1)[1]
    nosaukums_dzesanai = bez_numura.split(" (")[0]
    
    for i, ieraksts in enumerate(katalogs):
        if ieraksts["nosaukums"] == nosaukums_dzesanai:
            katalogs.pop(i)
            break
    
    atjaunot_sarakstu()
    messagebox.showinfo("Dzēsts", f"Ieraksts '{nosaukums_dzesanai}' tika izdzēsts.")


# --- 3.4. IZVĒLES FUNKCIJA Nr. 1: "Ko skatīties / spēlēt šovakar?" ---
def ko_skatities_sovakar():
    # Atlasām tikai tos ierakstus, kuru statuss ir "Plānots"
    planotie = [ieraksts for ieraksts in katalogs if ieraksts["statuss"] == "Plānots"]
    
    # ROBEŽGADĪJUMS: Pārbaudām, vai plānoto saraksts nav tukšs (lai nenokristu ar IndexError)
    if not planotie:
        messagebox.showinfo("Nav plānotu ierakstu", "Plānoto sarakstā šobrīd nav neviena ieraksta!")
        return
    
    # Nejauši izvēlamies vienu ierakstu no plānotajiem
    izvele = random.choice(planotie)
    messagebox.showinfo(
        "Šovakara ieteikums 🎲", 
        f"Šovakar iesakām izbaudīt:\n\n🎬 {izvele['nosaukums']}\nTips: {izvele['tips']} | Žanrs: {izvele['zanrs']}"
    )


# --- 3.5. IZVĒLES FUNKCIJA Nr. 3: "Kataloga statistika" ---
def paradit_statistiku():
    # Aprēķinām kopējo ierakstu skaitu katalogā
    kopejais_skaits = len(katalogs)
    
    # Atlasām tikai tos vērtējumus, kas ir lielāki par 0 (ignorējam "Plānots" ar vērtējumu 0,
    # lai tie mākslīgi nesamazinātu vidējo vērtējumu)
    novertetie = [ieraksts["vertejums"] for ieraksts in katalogs if ieraksts["vertejums"] > 0]
    
    # ROBEŽGADĪJUMS: Pārbaudām dalīšanu ar 0 (ja katalogā nav neviena novērtēta ieraksta)
    if len(novertetie) == 0:
        videjais_teksts = "Nav novērtētu ierakstu (0)"
    else:
        # Aprēķinām vidējo aritmētisko un noapaļojam līdz 1 ciparam aiz komata
        videjais = sum(novertetie) / len(novertetie)
        videjais_teksts = f"{videjais:.1f} / 10 (balstīts uz {len(novertetie)} ierakstiem)"
        
    # Parādām aprēķināto statistiku uznirstošajā logā
    messagebox.showinfo(
        "Kataloga statistika 📊",
        f"Kopējais ierakstu skaits katalogā: {kopejais_skaits}\n"
        f"Vidējais vērtējums: {videjais_teksts}"
    )


# ==============================================================================
# 4. SADAĻA: GRAFISKĀ INTERFEISA (LOGA UN ELEMENTU) IZVEIDE
# ==============================================================================
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v1.0")
logs.geometry("660x640")
logs.configure(bg="#2b2d42")  # Galvenā loga tumši zilā fona krāsa

# --- 4.1. Virsraksts ---
virsraksts = tk.Label(
    logs, 
    text="🎬 Mans filmu un spēļu katalogs 🎮", 
    font=("Arial", 16, "bold"),
    bg="#2b2d42", 
    fg="#edf2f4"
)
virsraksts.pack(pady=(15, 10))

# --- 4.2. Meklēšanas un filtrēšanas bloks ---
filtra_ramis = tk.LabelFrame(logs, text=" 🔍 Meklēšana un filtrēšana ", font=("Arial", 10, "bold"), bg="#8d99ae", fg="#1d1e2c", padx=12, pady=8)
filtra_ramis.pack(pady=5, padx=20, fill="x")

tk.Label(filtra_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))
filtra_tips_var = tk.StringVar(value="Visi")
izvelne_filtrs = tk.OptionMenu(filtra_ramis, filtra_tips_var, "Visi", "Filma", "Spēle", command=lambda _: atjaunot_sarakstu())
izvelne_filtrs.config(width=7, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0, font=("Arial", 9))
izvelne_filtrs.pack(side="left", padx=(0, 12))

tk.Label(filtra_ramis, text="Meklēt:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))
ievade_meklet = tk.Entry(filtra_ramis, width=25, font=("Arial", 10))
ievade_meklet.pack(side="left", padx=(0, 8))
ievade_meklet.bind("<KeyRelease>", lambda event: atjaunot_sarakstu())  # Filtrē uzreiz rakstot

poga_notirit = tk.Button(filtra_ramis, text="Notīrīt", command=notirit_filtru, font=("Arial", 9, "bold"), bg="#2b2d42", fg="white", padx=8, pady=2, cursor="hand2")
poga_notirit.pack(side="left")

# --- 4.3. Saraksta attēlošanas bloks ---
saraksta_ramis = tk.Frame(logs, bg="#2b2d42")
saraksta_ramis.pack(pady=8, padx=20)

saraksta_logs = tk.Listbox(saraksta_ramis, width=76, height=9, font=("Consolas", 10), bg="#edf2f4", fg="#1d1e2c", selectbackground="#8d99ae")
saraksta_logs.pack()

# --- 4.4. Jauna ieraksta ievades bloks (.grid() režģis) ---
ievades_ramis = tk.LabelFrame(logs, text=" Pievienot jaunu ierakstu ", font=("Arial", 11, "bold"), bg="#8d99ae", fg="#1d1e2c", padx=20, pady=12)
ievades_ramis.pack(pady=10, padx=20, fill="x")

# 0. rinda: Nosaukums
tk.Label(ievades_ramis, text="Nosaukums:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=4)
ievade_nosaukums = tk.Entry(ievades_ramis, width=35, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=10, pady=4)

# 1. rinda: Tips
tk.Label(ievades_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=4)
tips_var = tk.StringVar(value="Filma")
izvelne_tips = tk.OptionMenu(ievades_ramis, tips_var, *ATLAUTIE_TIPI)
izvelne_tips.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_tips.grid(row=1, column=1, sticky="w", padx=10, pady=4)

# 2. rinda: Žanrs
tk.Label(ievades_ramis, text="Žanrs:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="w", pady=4)
ievade_zanrs = tk.Entry(ievades_ramis, width=35, font=("Arial", 10))
ievade_zanrs.grid(row=2, column=1, sticky="w", padx=10, pady=4)

# 3. rinda: Vērtējums
tk.Label(ievades_ramis, text="Vērtējums (0-10):", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="w", pady=4)
ievade_vertejums = tk.Entry(ievades_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=3, column=1, sticky="w", padx=10, pady=4)

# 4. rinda: Statuss
tk.Label(ievades_ramis, text="Statuss:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=4, column=0, sticky="w", pady=4)
statuss_var = tk.StringVar(value="Pabeigts")
izvelne_statuss = tk.OptionMenu(ievades_ramis, statuss_var, *ATLAUTIE_STATUSA_VEIDI)
izvelne_statuss.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_statuss.grid(row=4, column=1, sticky="w", padx=10, pady=4)

# --- 4.5. Darbību pogu bloks ---
pogu_ramis = tk.Frame(logs, bg="#2b2d42")
pogu_ramis.pack(pady=10)

poga_pievienot = tk.Button(pogu_ramis, text="➕ Pievienot", command=pievienot_ierakstu, font=("Arial", 10, "bold"), bg="#2a9d8f", fg="white", padx=12, pady=6, cursor="hand2")
poga_pievienot.pack(side="left", padx=5)

poga_sovakar = tk.Button(pogu_ramis, text="🎲 Ko skatīties šovakar?", command=ko_skatities_sovakar, font=("Arial", 10, "bold"), bg="#f4a261", fg="#1d1e2c", padx=12, pady=6, cursor="hand2")
poga_sovakar.pack(side="left", padx=5)

poga_statistika = tk.Button(pogu_ramis, text="📊 Statistika", command=paradit_statistiku, font=("Arial", 10, "bold"), bg="#457b9d", fg="white", padx=12, pady=6, cursor="hand2")
poga_statistika.pack(side="left", padx=5)

poga_dzest = tk.Button(pogu_ramis, text="🗑️ Dzēst", command=dzest_izveleto, font=("Arial", 10, "bold"), bg="#ef233c", fg="white", padx=12, pady=6, cursor="hand2")
poga_dzest.pack(side="left", padx=5)


# ==============================================================================
# 5. SADAĻA: PROGRAMMAS PALAIŠANA
# ==============================================================================
atjaunot_sarakstu()  # Ielādējam sākuma sarakstu ekrānā
logs.mainloop()      # Palaižam galveno loga ciklu