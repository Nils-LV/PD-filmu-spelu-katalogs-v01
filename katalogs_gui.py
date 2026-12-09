# Importējam tkinter bibliotēku grafiskā loga (GUI) izveidei un saīsinām tās nosaukumu uz "tk"
import tkinter as tk
# No tkinter atsevišķi importējam messagebox moduli uznirstošo kļūdu un paziņojumu logu rādīšanai
from tkinter import messagebox

# Sākotnējie dati: saraksts (list), kurā katrs elements ir vārdnīca (dictionary) ar informāciju par filmu vai spēli
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Funkcija, kas pārzīmē sarakstu ekrānā katru reizi, kad tajā ir kādas izmaiņas
def atjaunot_sarakstu():
    # Izdzēšam visu esošo tekstu saraksta logā no sākuma (0) līdz beigām (tk.END), lai ieraksti nedublētos
    saraksta_logs.delete(0, tk.END)
    
    # Ejot cauri sarakstam "katalogs", enumerate(..., start=1) katram ierakstam piešķir kārtas numuru (nr), sākot no 1
    for nr, ieraksts in enumerate(katalogs, start=1):
        # Saliekam kopā vienu smuku teksta rindiņu ar visiem datiem par konkrēto filmu/spēli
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

    # Pārbaudām, vai "Nosaukums" vai "Žanrs" nav atstāts tukšs
    if not n or not z:
        # Parādām kļūdas logu un ar "return" pārtraucam funkciju, lai tukšs ieraksts netiktu pievienots
        messagebox.showerror("Kļūda", "Lūdzu, aizpildi 'Nosaukums' un 'Žanrs' laukus!")
        return

    # Pārbaudām, vai vērtējums ir derīgs skaitlis (izmantojam try-except, lai programma nenokārtos, ja ievadīti burti)
    try:
        v = int(v_teksts)                   # Mēģinām pārvērst ievadīto tekstu par veselu skaitli
        if v < 0 or v > 10:                 # Pārbaudām, vai skaitlis ir atļautajā intervālā no 0 līdz 10
            raise ValueError              # Ja nav, mākslīgi izsaucam kļūdu, lai pārietu uz except bloku
    except ValueError:
        # Ja neizdevās pārvērst par skaitli vai tas nav robežās 0-10, rādām kļūdas paziņojumu
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
        return

    # Ja visas pārbaudes ir veiksmīgas, pievienojam jaunu vārdnīcu mūsu "katalogs" sarakstam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Notīrām visus ievades laukus, lai būtu ērti rakstīt nākamo ierakstu
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")                   # Atgriežam izvēlni uz noklusējuma vērtību "Filma"
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")             # Atgriežam izvēlni uz noklusējuma vērtību "Pabeigts"
    
    # Izsaucam funkciju, lai saraksts uz ekrāna atjaunotos un parādītu jauno ierakstu
    atjaunot_sarakstu()
    # Parādām zaļu/informatīvu uznirstošo logu, ka viss izdevās
    messagebox.showinfo("Veiksmīgi", f"'{n}' ir pievienots katalogam!")

# =====================================================================
# GRAFISKĀ INTERFEISA (LOGA UN ELEMENTU) IZVEIDE
# =====================================================================

# Izveidojam galveno programmas logu
logs = tk.Tk()
# Uzstādām loga augšējās joslas nosaukumu
logs.title("Filmu un spēļu katalogs v0.2")
# Uzstādām loga sākotnējo izmēru (platums x augstums pikseļos)
logs.geometry("560x530")
# Uzstādām galvenā loga fona krāsu (HEX krāsu kods)
logs.configure(bg="#2b2d42")

# Izveidojam un novietojam galveno virsrakstu loga augšpusē
virsraksts = tk.Label(
    logs, 
    text="🎬 Mans filmu un spēļu katalogs 🎮", 
    font=("Arial", 16, "bold"),             # Fonts, izmērs un treknraksts
    bg="#2b2d42",                           # Fona krāsa (tāda pati kā logam, lai saplūst)
    fg="#edf2f4"                            # Teksta krāsa (gaiši pelēka/balta)
)
virsraksts.pack(pady=(15, 10))              # Novietojam ar atkāpi: 15px no augšas, 10px no apakšas

# --- 1. BLOKS: Saraksta rāmis (Frame) ---
# Frame darbojas kā neredzama kastīte, kurā sagrupēt elementus
saraksta_ramis = tk.Frame(logs, bg="#2b2d42")
saraksta_ramis.pack(pady=5, padx=20)

# Izveidojam Listbox (saraksta lodziņu), kurā rādīsies pievienotās filmas un spēles
saraksta_logs = tk.Listbox(
    saraksta_ramis,                         # Ievietojam to saraksta rāmī
    width=65,                               # Platums rakstzīmēs
    height=9,                               # Augstums rindiņās
    font=("Consolas", 10),                  # Monospace fonts, lai simboli smuki izlīdzinās
    bg="#edf2f4",                           # Gaišs fons pašam sarakstam
    fg="#1d1e2c",                           # Tumšs teksts
    selectbackground="#8d99ae"              # Krāsa, kad lietotājs uzklikšķina uz kādas rindas
)
saraksta_logs.pack()

# --- 2. BLOKS: Ievades formas rāmis ar apmali un virsrakstu (LabelFrame) ---
ievades_ramis = tk.LabelFrame(
    logs, 
    text=" Pievienot jaunu ierakstu ",      # Teksts, kas parādās rāmja augšējā līnijā
    font=("Arial", 11, "bold"),
    bg="#8d99ae",                           # Gaišāka fona krāsa izcēlumam
    fg="#1d1e2c",
    padx=20,                                # Iekšējā atkāpe no sāniem
    pady=15                                 # Iekšējā atkāpe no augšas un apakšas
)
# fill="x" liek rāmim izstiepties pa visu loga platumu (ievērojot padx=20 atkāpes)
ievades_ramis.pack(pady=15, padx=20, fill="x")

# Iekštelpās "ievades_ramis" izmantojam .grid() (režģi ar rindām 'row' un kolonnām 'column')
# sticky="w" (West) izlīdzina elementu pa kreiso malu

# 0. rinda: Nosaukums
tk.Label(ievades_ramis, text="Nosaukums:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=4)
ievade_nosaukums = tk.Entry(ievades_ramis, width=32, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=10, pady=4)

# 1. rinda: Tips (izkrītošā izvēlne OptionMenu)
tk.Label(ievades_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=4)
tips_var = tk.StringVar(value="Filma")      # Speciāls Tkinter mainīgais, kas glabā izvēlnes pašreizējo vērtību
izvelne_tips = tk.OptionMenu(ievades_ramis, tips_var, "Filma", "Spēle") # Izvēlne ar 2 variantiem
izvelne_tips.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0) # Noformējam pogas izskatu
izvelne_tips.grid(row=1, column=1, sticky="w", padx=10, pady=4)

# 2. rinda: Žanrs
tk.Label(ievades_ramis, text="Žanrs:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="w", pady=4)
ievade_zanrs = tk.Entry(ievades_ramis, width=32, font=("Arial", 10))
ievade_zanrs.grid(row=2, column=1, sticky="w", padx=10, pady=4)

# 3. rinda: Vērtējums
tk.Label(ievades_ramis, text="Vērtējums (0-10):", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="w", pady=4)
ievade_vertejums = tk.Entry(ievades_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=3, column=1, sticky="w", padx=10, pady=4)

# 4. rinda: Statuss (izkrītošā izvēlne OptionMenu)
tk.Label(ievades_ramis, text="Statuss:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=4, column=0, sticky="w", pady=4)
statuss_var = tk.StringVar(value="Pabeigts") # Mainīgais, kas glabā izvēlēto statusu
izvelne_statuss = tk.OptionMenu(ievades_ramis, statuss_var, "Pabeigts", "Plānots")
izvelne_statuss.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_statuss.grid(row=4, column=1, sticky="w", padx=10, pady=4)

# --- Poga ieraksta pievienošanai ---
poga_pievienot = tk.Button(
    logs, 
    text="Pievienot katalogam", 
    command=pievienot_ierakstu,             # Norādām funkciju, kas jāizsauc klikšķa brīdī (bez iekavām!)
    font=("Arial", 11, "bold"),
    bg="#ef233c",                           # Spilgti sarkana poga
    fg="white",                             # Balts teksts uz pogas
    activebackground="#d90429",             # Tumšāka krāsa brīdī, kad poga tiek nospiesta
    activeforeground="white",
    padx=15,                                # Iekšējā atkāpe pogas sānos
    pady=6,                                 # Iekšējā atkāpe pogas augšā/apakšā
    cursor="hand2"                          # Peles kursors pārvēršas par "rociņu", uzbraucot uz pogas
)
poga_pievienot.pack(pady=5)

# Pirmo reizi izsaucam saraksta atjaunošanu, lai uzreiz pie palaišanas parādītos 4 sākotnējie ieraksti
atjaunot_sarakstu()

# Palaižam galveno programmas ciklu — bez šīs rindas logs uzreiz aizvērtos ciet
logs.mainloop()