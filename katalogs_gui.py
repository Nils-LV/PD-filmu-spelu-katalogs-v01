# ==============================================================================
# 1. SADAĻA: BIBLIOTĒKU IMPORTĒŠANA
# ==============================================================================
import tkinter as tk                     # Importējam grafiskā interfeisa bibliotēku un saīsinām tās nosaukumu uz "tk"
from tkinter import messagebox           # Importējam moduli uznirstošo kļūdu, brīdinājumu un info logu rādīšanai
import random                            # Importējam moduli nejaušas izvēles veikšanai ("Ko skatīties šovakar?")


# ==============================================================================
# 2. SADAĻA: SĀKOTNĒJIE DATI UN KONSTANTES
# ==============================================================================
# Galvenā datu struktūra: saraksts (list), kurā katrs elements ir vārdnīca (dict) ar 5 atslēgām
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Konstantes (nemainīgi saraksti) ar atļautajām vērtībām izvēlnēm un datu pārbaudei
ATLAUTIE_TIPI = ["Filma", "Spēle"]
ATLAUTIE_STATUSA_VEIDI = ["Pabeigts", "Plānots"]


# ==============================================================================
# 3. SADAĻA: PROGRAMMAS LOĢIKA UN FUNKCIJAS
# ==============================================================================

# --- 3.1. Saraksta atjaunošana, meklēšana un filtrēšana ---
def atjaunot_sarakstu():
    # Izdzēšam visu esošo saturu Listbox lodziņā no 0. pozīcijas līdz beigām (tk.END), lai ieraksti nedublētos
    saraksta_logs.delete(0, tk.END)
    
    # Nolasām lietotāja izvēlēto filtru ("Visi", "Filma" vai "Spēle")
    izveletais_tips = filtra_tips_var.get()
    # Nolasām meklēšanas laukā ierakstīto tekstu, noņemam atstarpes (.strip) un pārvēršam mazajos burtos (.lower)
    meklesanas_teksts = ievade_meklet.get().strip().lower()
    
    # Izveidojam tukšu palīgsarakstu, kurā sakrāsim tikai filtram atbilstošos ierakstus
    atbilstosie_ieraksti = []
    
    # Ejot cauri katram ierakstam galvenajā katalogā:
    for ieraksts in katalogs:
        # Pārbaudām tipu: True, ja izvēlēts "Visi" VAI ieraksta tips sakrīt ar izvēlēto
        tips_atbilst = (izveletais_tips == "Visi") or (ieraksts["tips"] == izveletais_tips)
        
        # Pārbaudām meklēšanas tekstu: meklējam vārda daļu (in) nosaukumā VAI žanrā (arī mazajos burtos)
        teksts_atbilst = (
            meklesanas_teksts in ieraksts["nosaukums"].lower() or 
            meklesanas_teksts in ieraksts["zanrs"].lower()
        )
        
        # Ja abi nosacījumi ir patiesi (True), pievienojam ierakstu atlases sarakstam
        if tips_atbilst and teksts_atbilst:
            atbilstosie_ieraksti.append(ieraksts)
            
    # ROBEŽGADĪJUMS (Meklēšana): Ja pēc filtra nekas netika atrasts, ekrānā parādām skaidru ziņu
    if not atbilstosie_ieraksti:
        saraksta_logs.insert(tk.END, "Nekas netika atrasts")
        return  # Pārtraucam funkcijas darbību, lai tālāk nekas netiktu zīmēts

    # Ar enumerate(..., start=1) piešķiram katram atrastajam ierakstam kārtas numuru, sākot no 1
    for nr, ieraksts in enumerate(atbilstosie_ieraksti, start=1):
        # Formatējam vienu pārskatāmu teksta rindiņu ar f-string palīdzību
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        # Ievietojam izveidoto rindiņu saraksta loga apakšā
        saraksta_logs.insert(tk.END, teksts)


def notirit_filtru():
    filtra_tips_var.set("Visi")             # Atgriežam tipa izvēlni uz "Visi"
    ievade_meklet.delete(0, tk.END)         # Iztīrām meklēšanas teksta lauku
    atjaunot_sarakstu()                     # Pārzīmējam pilno sarakstu bez filtriem


# --- 3.2. Jauna ieraksta pievienošana (ar visām datu pārbaudēm) ---
def pievienot_ierakstu():
    # Nolasām ievadītos datus no laukiem un ar .strip() nogriežam liekās atstarpes malās
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = statuss_var.get()

    # 1. PĀRBAUDE: Nosaukums un žanrs nedrīkst būt tukši vai sastāvēt tikai no atstarpēm
    if n == "" or z == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return  # Apstādinām pievienošanu

    # 2. PĀRBAUDE: Vērtējumam jābūt veselam skaitlim robežās no 0 līdz 10
    try:
        v = int(v_teksts)                   # Mēģinām pārvērst tekstu par veselu skaitli (int)
        if not (0 <= v <= 10):              # Pārbaudām, vai skaitlis ir intervālā [0; 10]
            raise ValueError              # Ja nav, mākslīgi izsaucam ValueError kļūdu
    except ValueError:
        # Ja ievadīti burti (piem., "desmit") vai skaitlis ārpus 0–10, rādām kļūdas logu
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
        return

    # 3. PĀRBAUDE: Pārliecināmies, ka tips un statuss ir starp atļautajām vērtībām
    if t not in ATLAUTIE_TIPI or s not in ATLAUTIE_STATUSA_VEIDI:
        messagebox.showerror("Kļūda", "Izvēlēts neatļauts tips vai statuss!")
        return

    # Pievienojam jaunu vārdnīcu galvenajam kataloga sarakstam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Notīrām ievades laukus un atgriežam izvēlnes noklusējuma stāvoklī
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")
    
    atjaunot_sarakstu()                     # Atjaunojam redzamo sarakstu
    messagebox.showinfo("Veiksmīgi", f"'{n}' ir pievienots katalogam!")


# --- 3.3. Izvēlētā ieraksta dzēšana ---
def dzest_izveleto():
    # curselection() atgriež kortežu ar iezīmēto rindu kārtas numuriem (indeksiem)
    izveletais = saraksta_logs.curselection()
    
    # 4. PĀRBAUDE: Ja lietotājs nav iezīmējis nevienu rindu, parādām brīdinājumu (novēršam IndexError)
    if not izveletais:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā izvēlies ierakstu, kuru vēlies dzēst!")
        return
    
    # Nolasām iezīmētās rindas tekstu
    izveletais_teksts = saraksta_logs.get(izveletais[0])
    # Ja iezīmēts paziņojums "Nekas netika atrasts", nedarām neko
    if izveletais_teksts == "Nekas netika atrasts":
        return

    # Atdalām filmas/spēles nosaukumu no rindas teksta ("1. Interstellar (Filma) | ...")
    bez_numura = izveletais_teksts.split(". ", 1)[1]   # Noņemam kārtas numuru sākumā ("1. ")
    nosaukums_dzesanai = bez_numura.split(" (")[0]      # Paņemam visu līdz iekavai " ("
    
    # Atrodam īsto vārdnīcu galvenajā sarakstā un izdzēšam to ar .pop(i)
    for i, ieraksts in enumerate(katalogs):
        if ieraksts["nosaukums"] == nosaukums_dzesanai:
            katalogs.pop(i)
            break  # Pārtraucam ciklu, tiklīdz ieraksts ir atrasts un izdzēsts
    
    atjaunot_sarakstu()                     # Pārzīmējam sarakstu bez izdzēstā ieraksta
    messagebox.showinfo("Dzēsts", f"Ieraksts '{nosaukums_dzesanai}' tika izdzēsts.")


# --- 3.4. IZVĒLES FUNKCIJA Nr. 1: "Ko skatīties / spēlēt šovakar?" ---
def ko_skatities_sovakar():
    # Ar saraksta ģeneratoru (list comprehension) atlasām tikai ierakstus ar statusu "Plānots"
    planotie = [ieraksts for ieraksts in katalogs if ieraksts["statuss"] == "Plānots"]
    
    # ROBEŽGADĪJUMS: Pārbaudām, vai plānoto saraksts nav tukšs (citādi random.choice izmestu IndexError)
    if not planotie:
        messagebox.showinfo("Nav plānotu ierakstu", "Plānoto sarakstā šobrīd nav neviena ieraksta!")
        return
    
    # Nejauši izvēlamies vienu vārdnīcu no plānoto saraksta
    izvele = random.choice(planotie)
    # Parādām izvēlēto ieteikumu uznirstošajā logā
    messagebox.showinfo(
        "Šovakara ieteikums 🎲", 
        f"Šovakar iesakām izbaudīt:\n\n🎬 {izvele['nosaukums']}\nTips: {izvele['tips']} | Žanrs: {izvele['zanrs']}"
    )


# --- 3.5. IZVĒLES FUNKCIJA Nr. 3: "Kataloga statistika" ---
def paradit_statistiku():
    # len() saskaita, cik pavisam ierakstu atrodas katalogā
    kopejais_skaits = len(katalogs)
    
    # Atlasām tikai tos vērtējumus, kas ir lielāki par 0 (ignorējam "Plānots" ar 0, lai nesamazinātu vidējo)
    novertetie = [ieraksts["vertejums"] for ieraksts in katalogs if ieraksts["vertejums"] > 0]
    
    # ROBEŽGADĪJUMS: Pārbaudām, vai novērtēto skaits nav 0 (lai nenotiktu dalīšana ar nulli - ZeroDivisionError)
    if len(novertetie) == 0:
        videjais_teksts = "Nav novērtētu ierakstu (0)"
    else:
        # Aprēķinām vidējo aritmētisko (summa dalīta ar skaitu)
        videjais = sum(novertetie) / len(novertetie)
        # Noapaļojam vidējo vērtējumu līdz 1 ciparam aiz komata (:.1f)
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
logs = tk.Tk()                              # Izveidojam galveno programmas logu
logs.title("Filmu un spēļu katalogs v1.0")   # Iestatām loga nosaukumu virsraksta joslā
logs.geometry("660x640")                    # Iestatām loga izmēru pikseļos (platums x augstums)
logs.configure(bg="#2b2d42")                # Uzstādām galvenā loga tumši zilo fona krāsu

# --- 4.1. Virsraksts ---
virsraksts = tk.Label(
    logs,                                   # Piesaistām galvenajam logam
    text="🎬 Mans filmu un spēļu katalogs 🎮", # Virsraksta teksts
    font=("Arial", 16, "bold"),             # Fonts, izmērs 16 un treknraksts
    bg="#2b2d42",                           # Fona krāsa (tāda pati kā logam)
    fg="#edf2f4"                            # Teksta krāsa (gaiša)
)
virsraksts.pack(pady=(15, 10))              # Novietojam ar atkāpi: 15px no augšas, 10px no apakšas

# --- 4.2. Meklēšanas un filtrēšanas bloks ---
# LabelFrame ir rāmis ar redzamu apmali un virsrakstu
filtra_ramis = tk.LabelFrame(logs, text=" 🔍 Meklēšana un filtrēšana ", font=("Arial", 10, "bold"), bg="#8d99ae", fg="#1d1e2c", padx=12, pady=8)
filtra_ramis.pack(pady=5, padx=20, fill="x") # fill="x" izstiepj rāmi pa visu loga platumu

# Teksts "Tips:" filtra blokā; side="left" novieto elementus vienu otram blakus no kreisās puses
tk.Label(filtra_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))

filtra_tips_var = tk.StringVar(value="Visi") # Mainīgais, kas glabā izvēlēto filtra tipu
# OptionMenu izveido izkrītošo izvēlni; command= automātiski atjauno sarakstu pie izvēles maiņas
izvelne_filtrs = tk.OptionMenu(filtra_ramis, filtra_tips_var, "Visi", "Filma", "Spēle", command=lambda _: atjaunot_sarakstu())
izvelne_filtrs.config(width=7, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0, font=("Arial", 9))
izvelne_filtrs.pack(side="left", padx=(0, 12))

# Teksts "Meklēt:" un ievades lauks Entry
tk.Label(filtra_ramis, text="Meklēt:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))
ievade_meklet = tk.Entry(filtra_ramis, width=25, font=("Arial", 10))
ievade_meklet.pack(side="left", padx=(0, 8))
# .bind("<KeyRelease>", ...) izsauc saraksta atjaunošanu katru reizi, kad lietotājs atlaiž tastatūras taustiņu
ievade_meklet.bind("<KeyRelease>", lambda event: atjaunot_sarakstu())

# Poga meklēšanas lauka un filtra notīrīšanai
poga_notirit = tk.Button(filtra_ramis, text="Notīrīt", command=notirit_filtru, font=("Arial", 9, "bold"), bg="#2b2d42", fg="white", padx=8, pady=2, cursor="hand2")
poga_notirit.pack(side="left")

# --- 4.3. Saraksta attēlošanas bloks ---
saraksta_ramis = tk.Frame(logs, bg="#2b2d42") # Neredzams konteiners saraksta lodziņam
saraksta_ramis.pack(pady=8, padx=20)

# Listbox rāda saraksta rindas; Consolas ir vienāda platuma (monospace) fonts labākai izlīdzināšanai
saraksta_logs = tk.Listbox(saraksta_ramis, width=76, height=9, font=("Consolas", 10), bg="#edf2f4", fg="#1d1e2c", selectbackground="#8d99ae")
saraksta_logs.pack()

# --- 4.4. Jauna ieraksta ievades bloks (.grid() režģis) ---
ievades_ramis = tk.LabelFrame(logs, text=" Pievienot jaunu ierakstu ", font=("Arial", 11, "bold"), bg="#8d99ae", fg="#1d1e2c", padx=20, pady=12)
ievades_ramis.pack(pady=10, padx=20, fill="x")

# Iekštelpās "ievades_ramis" izmantojam .grid(row=..., column=...), kas sakārto elementus tabulas šūnās
# sticky="w" (West) piespiež elementu šūnas kreisajai malai

# 0. rinda: Nosaukums (0. kolonnā nosaukums, 1. kolonnā ievades lauks)
tk.Label(ievades_ramis, text="Nosaukums:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=4)
ievade_nosaukums = tk.Entry(ievades_ramis, width=35, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=10, pady=4)

# 1. rinda: Tips (OptionMenu izkrītošā izvēlne)
tk.Label(ievades_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=4)
tips_var = tk.StringVar(value="Filma")      # Noklusējuma vērtība ir "Filma"
izvelne_tips = tk.OptionMenu(ievades_ramis, tips_var, *ATLAUTIE_TIPI) # * izpako sarakstu kā atsevišķus argumentus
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

# 4. rinda: Statuss (OptionMenu izkrītošā izvēlne)
tk.Label(ievades_ramis, text="Statuss:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=4, column=0, sticky="w", pady=4)
statuss_var = tk.StringVar(value="Pabeigts") # Noklusējuma vērtība ir "Pabeigts"
izvelne_statuss = tk.OptionMenu(ievades_ramis, statuss_var, *ATLAUTIE_STATUSA_VEIDI)
izvelne_statuss.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_statuss.grid(row=4, column=1, sticky="w", padx=10, pady=4)

# --- 4.5. Darbību pogu bloks ---
pogu_ramis = tk.Frame(logs, bg="#2b2d42")     # Rāmis, lai visas 4 pogas stāvētu vienā rindā blakus
pogu_ramis.pack(pady=10)

# Katrai pogai ar command=... piesaistām atbilstošo funkciju (rakstām funkcijas nosaukumu BEZ iekavām!)
poga_pievienot = tk.Button(pogu_ramis, text="➕ Pievienot", command=pievienot_ierakstu, font=("Arial", 10, "bold"), bg="#2a9d8f", fg="white", padx=12, pady=6, cursor="hand2")
poga_pievienot.pack(side="left", padx=5)

poga_sovakar = tk.Button(pogu_ramis, text="🎲 Ko skatīties/spelet šovakar?", command=ko_skatities_sovakar, font=("Arial", 10, "bold"), bg="#f4a261", fg="#1d1e2c", padx=12, pady=6, cursor="hand2")
poga_sovakar.pack(side="left", padx=5)

poga_statistika = tk.Button(pogu_ramis, text="📊 Statistika", command=paradit_statistiku, font=("Arial", 10, "bold"), bg="#457b9d", fg="white", padx=12, pady=6, cursor="hand2")
poga_statistika.pack(side="left", padx=5)

poga_dzest = tk.Button(pogu_ramis, text="🗑️ Dzēst", command=dzest_izveleto, font=("Arial", 10, "bold"), bg="#ef233c", fg="white", padx=12, pady=6, cursor="hand2")
poga_dzest.pack(side="left", padx=5)


# ==============================================================================
# 5. SADAĻA: PROGRAMMAS PALAIŠANA
# ==============================================================================
atjaunot_sarakstu()  # Pirmo reizi izsaucam funkciju, lai uz ekrāna parādītos sākotnējie 4 ieraksti
logs.mainloop()      # Palaižam bezgalīgo grafiskā loga notikumu ciklu (gaida lietotāja klikšķus)