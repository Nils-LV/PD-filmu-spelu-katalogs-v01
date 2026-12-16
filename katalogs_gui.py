# ==============================================================================
# 1. SADAĻA: BIBLIOTĒKU IMPORTĒŠANA
# ==============================================================================
import tkinter as tk                     # Importējam grafiskā interfeisa bibliotēku un saīsinām tās nosaukumu uz "tk"
from tkinter import messagebox           # Importējam moduli uznirstošo kļūdu, brīdinājumu un info logu rādīšanai
import random                            # Importējam moduli nejaušas izvēles veikšanai ("Ko skatīties šovakar?")


# ==============================================================================
# 2. SADAĻA: SĀKOTNĒJIE DATI UN KONSTANTES
# ==============================================================================
# Galvenā datu struktūra: saraksts (list), kurā katrs elements ir vārdnīca (dict) ar 7 atslēgām
katalogs = [
    {
        "nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi",
        "vertejums": 9, "statuss": "Pabeigts", "varoni": "Cooper, Murph",
        "iemesls": "Lieliska mūzika un kosmosa atmosfēra"
    },
    {
        "nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG",
        "vertejums": 10, "statuss": "Pabeigts", "varoni": "Geralt, Ciri, Yennefer",
        "iemesls": "Aizraujošs stāsts un plaša atvērtā pasaule"
    },
    {
        "nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi",
        "vertejums": 0, "statuss": "Plānots", "varoni": "Paul Atreides, Chani",
        "iemesls": "Patika pirmā daļa un iespaidīgie specefekti"
    },
    {
        "nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox",
        "vertejums": 8, "statuss": "Pabeigts", "varoni": "", # Tukša virkne, jo spēlei nav galveno varoņu
        "iemesls": "Brīvība būvēt jebko un spēlēt ar draugiem"
    }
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
        
        # Pārbaudām meklēšanas tekstu: meklējam vārda daļu (in) nosaukumā, žanrā, varoņos VAI iemeslā
        teksts_atbilst = (
            meklesanas_teksts in ieraksts["nosaukums"].lower() or 
            meklesanas_teksts in ieraksts["zanrs"].lower() or
            meklesanas_teksts in ieraksts["varoni"].lower() or
            meklesanas_teksts in ieraksts["iemesls"].lower()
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
        # Pārbaudām, vai ierakstam ir norādīti galvenie varoņi (ja lauks nav tukšs, pievienojam to tekstam)
        if ieraksts["varoni"] != "":
            varonu_teksts = f" | Varoņi: {ieraksts['varoni']}"
        else:
            varonu_teksts = ""  # Ja varoņu nav, atstājam tukšu, lai nebūtu lieku simbolu
            
        # Saliekam kopā vienu pārskatāmu teksta rindiņu ar f-string palīdzību
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
            f"{varonu_teksts} | Patīk, jo: {ieraksts['iemesls']}"
        )
        # Ievietojam izveidoto rindiņu saraksta loga apakšā
        saraksta_logs.insert(tk.END, teksts)


def notirit_filtru():
    filtra_tips_var.set("Visi")             # Atgriežam tipa izvēlni uz "Visi"
    ievade_meklet.delete(0, tk.END)         # Iztīrām meklēšanas teksta lauku
    atjaunot_sarakstu()                     # Pārzīmējam pilno sarakstu bez filtriem


# --- 3.2. Pilnās informācijas parādīšana ar dubultklikšķi ---
def paradit_detalas(event):
    # Nolasām, uz kuras rindas lietotājs izdarīja dubultklikšķi (curselection atgriež indeksa numuru)
    izveletais = saraksta_logs.curselection()
    if not izveletais:
        return  # Ja iezīmēts tukšums, nedarām neko
        
    # Nolasām iezīmētās rindas tekstu
    izveletais_teksts = saraksta_logs.get(izveletais[0])
    # Ja iezīmēts paziņojums "Nekas netika atrasts", logu neatveram
    if izveletais_teksts == "Nekas netika atrasts":
        return

    # Izvelkam nosaukumu no rindas teksta ("1. Interstellar (Filma) | ...")
    bez_numura = izveletais_teksts.split(". ", 1)[1]   # Noņemam kārtas numuru sākumā ("1. ")
    nosaukums = bez_numura.split(" (")[0]              # Paņemam tekstu līdz iekavai " ("
    
    # Atrodam atbilstošo vārdnīcu katalogā un parādām visu tās informāciju pa rindiņām
    for ieraksts in katalogs:
        if ieraksts["nosaukums"] == nosaukums:
            # Ja varoņu lauks ir tukšs, parādām tekstu "Nav norādīti"
            varoni_teksts = ieraksts["varoni"] if ieraksts["varoni"] else "Nav norādīti"
            messagebox.showinfo(
                f"Detaļas: {ieraksts['nosaukums']}",
                f"Nosaukums: {ieraksts['nosaukums']}\n"
                f"Tips: {ieraksts['tips']}\n"
                f"Žanrs: {ieraksts['zanrs']}\n"
                f"Vērtējums: {ieraksts['vertejums']}/10\n"
                f"Statuss: {ieraksts['statuss']}\n"
                f"Galvenie varoņi: {varoni_teksts}\n\n"
                f"Iemesls, kāpēc patīk:\n{ieraksts['iemesls']}"
            )
            break  # Pārtraucam ciklu, jo ieraksts jau atrasts


# --- 3.3. Jauna ieraksta pievienošana (ar visām datu pārbaudēm) ---
def pievienot_ierakstu():
    # Nolasām visus ievades laukus un ar .strip() noņemam liekās atstarpes sākumā un beigās
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = statuss_var.get()
    varoni = ievade_varoni.get().strip()    # Neobligāts lauks (drīkst atstāt tukšu "")
    iemesls = ievade_iemesls.get().strip()  # Obligāts lauks — iemesls, kāpēc patīk

    # 1. PĀRBAUDE: Nosaukums, žanrs un iemesls nedrīkst būt tukši vai saturēt tikai atstarpes
    if n == "" or z == "" or iemesls == "":
        messagebox.showerror("Kļūda", "Nosaukums, žanrs un iemesls, kāpēc patīk, nedrīkst būt tukši!")
        return  # Pārtraucam pievienošanu

    # 2. PĀRBAUDE: Vērtējumam jābūt veselam skaitlim robežās no 0 līdz 10
    try:
        v = int(v_teksts)                   # Mēģinām pārvērst ievadīto tekstu par veselu skaitli (int)
        if not (0 <= v <= 10):              # Pārbaudām, vai skaitlis atrodas intervālā no 0 līdz 10
            raise ValueError              # Ja nav, mākslīgi izsaucam kļūdu, lai pārietu uz except bloku
    except ValueError:
        # Ja ievadīti burti vai skaitlis ārpus 0–10, parādām kļūdas paziņojumu
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
        return

    # 3. PĀRBAUDE: Pārliecināmies, ka tips un statuss ir atļauto vērtību sarakstā
    if t not in ATLAUTIE_TIPI or s not in ATLAUTIE_STATUSA_VEIDI:
        messagebox.showerror("Kļūda", "Izvēlēts neatļauts tips vai statuss!")
        return

    # Pievienojam jaunu vārdnīcu galvenajam kataloga sarakstam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s,
        "varoni": varoni,
        "iemesls": iemesls
    })

    # Notīrām visus ievades laukus un atgriežam izvēlnes sākuma vērtībās
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")
    ievade_varoni.delete(0, tk.END)
    ievade_iemesls.delete(0, tk.END)
    
    atjaunot_sarakstu()                     # Atjaunojam redzamo sarakstu
    messagebox.showinfo("Veiksmīgi", f"'{n}' ir pievienots katalogam!")


# --- 3.4. Izvēlētā ieraksta dzēšana ---
def dzest_izveleto():
    # Nolasām iezīmētās rindas indeksu
    izveletais = saraksta_logs.curselection()
    
    # 4. PĀRBAUDE: Ja lietotājs nav iezīmējis nevienu rindu, parādām brīdinājumu (novēršam IndexError)
    if not izveletais:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā izvēlies ierakstu, kuru vēlies dzēst!")
        return
    
    izveletais_teksts = saraksta_logs.get(izveletais[0])
    # Neļaujam dzēst paziņojuma tekstu "Nekas netika atrasts"
    if izveletais_teksts == "Nekas netika atrasts":
        return

    # Izvelkam nosaukumu no rindas teksta ("1. Interstellar (Filma) | ...")
    bez_numura = izveletais_teksts.split(". ", 1)[1]
    nosaukums_dzesanai = bez_numura.split(" (")[0]
    
    # Atrodam ierakstu galvenajā katalogā pēc nosaukuma un izdzēšam to ar .pop(i)
    for i, ieraksts in enumerate(katalogs):
        if ieraksts["nosaukums"] == nosaukums_dzesanai:
            katalogs.pop(i)
            break
    
    atjaunot_sarakstu()                     # Pārzīmējam sarakstu
    messagebox.showinfo("Dzēsts", f"Ieraksts '{nosaukums_dzesanai}' tika izdzēsts.")


# --- 3.5. IZVĒLES FUNKCIJA Nr. 1: "Ko skatīties / spēlēt šovakar?" ---
def ko_skatities_sovakar():
    # Atlasām sarakstā tikai tos ierakstus, kuru statuss ir "Plānots"
    planotie = [ieraksts for ieraksts in katalogs if ieraksts["statuss"] == "Plānots"]
    
    # ROBEŽGADĪJUMS: Pārbaudām, vai plānoto saraksts nav tukšs (lai nenokristu ar IndexError)
    if not planotie:
        messagebox.showinfo("Nav plānotu ierakstu", "Plānoto sarakstā šobrīd nav neviena ieraksta!")
        return
    
    # Nejauši izvēlamies vienu ierakstu no plānoto saraksta
    izvele = random.choice(planotie)
    # Ja ierakstam ir norādīti varoņi, pievienojam tos paziņojuma tekstam
    varonu_info = f"\nGalvenie varoņi: {izvele['varoni']}" if izvele["varoni"] else ""
    
    messagebox.showinfo(
        "Šovakara ieteikums 🎲", 
        f"Šovakar iesakām izbaudīt:\n\n🎬 {izvele['nosaukums']}\n"
        f"Tips: {izvele['tips']} | Žanrs: {izvele['zanrs']}{varonu_info}\n"
        f"Kāpēc patīk: {izvele['iemesls']}"
    )


# --- 3.6. IZVĒLES FUNKCIJA Nr. 3: "Kataloga statistika" ---
def paradit_statistiku():
    # Saskaitām kopējo ierakstu skaitu katalogā
    kopejais_skaits = len(katalogs)
    # Atlasām tikai vērtējumus virs 0 (ignorējam "Plānots" ar 0, lai nesamazinātu vidējo)
    novertetie = [ieraksts["vertejums"] for ieraksts in katalogs if ieraksts["vertejums"] > 0]
    
    # ROBEŽGADĪJUMS: Pārbaudām dalīšanu ar 0 (ZeroDivisionError), ja nav neviena novērtēta ieraksta
    if len(novertetie) == 0:
        videjais_teksts = "Nav novērtētu ierakstu (0)"
    else:
        videjais = sum(novertetie) / len(novertetie)        # Aprēķinām vidējo aritmētisko
        videjais_teksts = f"{videjais:.1f} / 10 (balstīts uz {len(novertetie)} ierakstiem)"
        
    messagebox.showinfo(
        "Kataloga statistika 📊",
        f"Kopējais ierakstu skaits katalogā: {kopejais_skaits}\n"
        f"Vidējais vērtējums: {videjais_teksts}"
    )


# ==============================================================================
# 4. SADAĻA: GRAFISKĀ INTERFEISA (LOGA UN ELEMENTU) IZVEIDE
# ==============================================================================
logs = tk.Tk()                              # Izveidojam galveno programmas logu
logs.title("Filmu un spēļu katalogs v1.3")   # Uzstādām loga virsrakstu
logs.geometry("1020x740")                   # Iestatām loga izmēru pikseļos (platums x augstums)
logs.configure(bg="#2b2d42")                # Uzstādām galvenā loga tumši zilo fona krāsu

# --- 4.1. Virsraksts ---
virsraksts = tk.Label(
    logs,                                   # Piesaistām galvenajam logam
    text="🎬 Mans filmu un spēļu katalogs 🎮", # Teksts
    font=("Arial", 16, "bold"),             # Fonts, izmērs 16, treknraksts
    bg="#2b2d42",                           # Fona krāsa
    fg="#edf2f4"                            # Teksta krāsa
)
virsraksts.pack(pady=(15, 10))              # Novietojam logā ar atkāpēm (15px augšā, 10px apakšā)

# --- 4.2. Meklēšanas un filtrēšanas bloks ---
filtra_ramis = tk.LabelFrame(logs, text=" 🔍 Meklēšana un filtrēšana ", font=("Arial", 10, "bold"), bg="#8d99ae", fg="#1d1e2c", padx=12, pady=8)
filtra_ramis.pack(pady=5, padx=20, fill="x") # fill="x" izstiepj rāmi pa visu loga platumu

# Filtra tipa nosaukums un izkrītošā izvēlne
tk.Label(filtra_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))
filtra_tips_var = tk.StringVar(value="Visi") # Mainīgais izvēlētā filtra glabāšanai
# command=lambda _: atjaunot_sarakstu() automātiski pārzīmē sarakstu tiklīdz nomaina izvēlni
izvelne_filtrs = tk.OptionMenu(filtra_ramis, filtra_tips_var, "Visi", "Filma", "Spēle", command=lambda _: atjaunot_sarakstu())
izvelne_filtrs.config(width=7, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0, font=("Arial", 9))
izvelne_filtrs.pack(side="left", padx=(0, 12))

# Meklēšanas nosaukums un ievades lauks
tk.Label(filtra_ramis, text="Meklēt:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 4))
ievade_meklet = tk.Entry(filtra_ramis, width=35, font=("Arial", 10))
ievade_meklet.pack(side="left", padx=(0, 8))
# Saistām taustiņa atlaišanas notikumu (<KeyRelease>), lai filtrēšana notiktu uzreiz rakstot
ievade_meklet.bind("<KeyRelease>", lambda event: atjaunot_sarakstu())

# Poga filtra notīrīšanai
poga_notirit = tk.Button(filtra_ramis, text="Notīrīt", command=notirit_filtru, font=("Arial", 9, "bold"), bg="#2b2d42", fg="white", padx=8, pady=2, cursor="hand2")
poga_notirit.pack(side="left")

# Informatīvs padoms labajā malā (side="right")
tk.Label(filtra_ramis, text="💡 Dubultklikšķis uz rindas atver pilnu aprakstu", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 9, "italic")).pack(side="right")

# --- 4.3. Saraksta attēlošanas bloks AR RITJOSLĀM (Scrollbar) ---
# fill="both" un expand=True nodrošina, ka rāmis izstiepjas pa visu pieejamo platumu un augstumu
saraksta_ramis = tk.Frame(logs, bg="#2b2d42")
saraksta_ramis.pack(pady=8, padx=20, fill="both", expand=True)

# Vertikālā ritjosla (tīšanai uz augšu un leju) rāmja labajā malā
ritjosla_vert = tk.Scrollbar(saraksta_ramis, orient="vertical")
ritjosla_vert.pack(side="right", fill="y")

# Horizontālā ritjosla (tīšanai pa kreisi un pa labi gariem tekstiem) rāmja apakšā
ritjosla_horiz = tk.Scrollbar(saraksta_ramis, orient="horizontal")
ritjosla_horiz.pack(side="bottom", fill="x")

# Listbox saraksta lodziņš, kas savienots ar abām ritjoslām
saraksta_logs = tk.Listbox(
    saraksta_ramis,
    height=9,                               # Sākotnējais augstums rindiņās
    font=("Consolas", 10),                  # Vienāda platuma fonts, lai simboli smuki izlīdzinās
    bg="#edf2f4",                           # Gaišs fons
    fg="#1d1e2c",                           # Tumšs teksts
    selectbackground="#8d99ae",             # Iezīmētās rindas fona krāsa
    yscrollcommand=ritjosla_vert.set,       # Paziņo vertikālajai ritjoslai par saraksta pozīciju
    xscrollcommand=ritjosla_horiz.set       # Paziņo horizontālajai ritjoslai par saraksta pozīciju
)
saraksta_logs.pack(side="left", fill="both", expand=True)

# Savienojam ritjoslu bīdīšanu ar saraksta lodziņa satura pārvietošanu
ritjosla_vert.config(command=saraksta_logs.yview)
ritjosla_horiz.config(command=saraksta_logs.xview)

# Piesaistām dubultklikšķa notikumu (<Double-Button-1>) funkcijai paradit_detalas
saraksta_logs.bind("<Double-Button-1>", paradit_detalas)

# --- 4.4. Jauna ieraksta ievades bloks (.grid() režģis) ---
ievades_ramis = tk.LabelFrame(logs, text=" Pievienot jaunu ierakstu ", font=("Arial", 11, "bold"), bg="#8d99ae", fg="#1d1e2c", padx=20, pady=12)
ievades_ramis.pack(pady=10, padx=20, fill="x")

# 0. rinda: Nosaukums (0. kolonnā nosaukums, 1. kolonnā ievades lauks, sticky="w" izlīdzina pa kreisi)
tk.Label(ievades_ramis, text="Nosaukums:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=4)
ievade_nosaukums = tk.Entry(ievades_ramis, width=50, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=10, pady=4)

# 1. rinda: Tips (OptionMenu neļauj lietotājam kļūdīties rakstībā)
tk.Label(ievades_ramis, text="Tips:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=4)
tips_var = tk.StringVar(value="Filma")      # Noklusējuma vērtība
izvelne_tips = tk.OptionMenu(ievades_ramis, tips_var, *ATLAUTIE_TIPI) # *ATLAUTIE_TIPI padod "Filma", "Spēle"
izvelne_tips.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_tips.grid(row=1, column=1, sticky="w", padx=10, pady=4)

# 2. rinda: Žanrs
tk.Label(ievades_ramis, text="Žanrs:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="w", pady=4)
ievade_zanrs = tk.Entry(ievades_ramis, width=50, font=("Arial", 10))
ievade_zanrs.grid(row=2, column=1, sticky="w", padx=10, pady=4)

# 3. rinda: Vērtējums
tk.Label(ievades_ramis, text="Vērtējums (0-10):", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="w", pady=4)
ievade_vertejums = tk.Entry(ievades_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=3, column=1, sticky="w", padx=10, pady=4)

# 4. rinda: Statuss (OptionMenu izvēlne)
tk.Label(ievades_ramis, text="Statuss:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=4, column=0, sticky="w", pady=4)
statuss_var = tk.StringVar(value="Pabeigts") # Noklusējuma vērtība
izvelne_statuss = tk.OptionMenu(ievades_ramis, statuss_var, *ATLAUTIE_STATUSA_VEIDI)
izvelne_statuss.config(width=12, bg="#edf2f4", fg="#1d1e2c", highlightthickness=0)
izvelne_statuss.grid(row=4, column=1, sticky="w", padx=10, pady=4)

# 5. rinda: Galvenie varoņi (neobligāts lauks — drīkst atstāt tukšu)
tk.Label(ievades_ramis, text="Galvenie varoņi (ja nav, atstāj tukšu):", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=5, column=0, sticky="w", pady=4)
ievade_varoni = tk.Entry(ievades_ramis, width=50, font=("Arial", 10))
ievade_varoni.grid(row=5, column=1, sticky="w", padx=10, pady=4)

# 6. rinda: Iemesls, kāpēc patīk (obligāts lauks)
tk.Label(ievades_ramis, text="Iemesls, kāpēc patīk:", bg="#8d99ae", fg="#1d1e2c", font=("Arial", 10, "bold")).grid(row=6, column=0, sticky="w", pady=4)
ievade_iemesls = tk.Entry(ievades_ramis, width=50, font=("Arial", 10))
ievade_iemesls.grid(row=6, column=1, sticky="w", padx=10, pady=4)

# --- 4.5. Darbību pogu bloks ---
pogu_ramis = tk.Frame(logs, bg="#2b2d42")     # Rāmis, kas apvieno visas 4 darbību pogas vienā rindā
pogu_ramis.pack(pady=10)

# Poga ieraksta pievienošanai (zaļa)
poga_pievienot = tk.Button(pogu_ramis, text="➕ Pievienot", command=pievienot_ierakstu, font=("Arial", 10, "bold"), bg="#2a9d8f", fg="white", padx=12, pady=6, cursor="hand2")
poga_pievienot.pack(side="left", padx=5)

# Poga nejauša plānotā ieraksta ieteikšanai (oranža)
poga_sovakar = tk.Button(pogu_ramis, text="🎲 Ko skatīties šovakar?", command=ko_skatities_sovakar, font=("Arial", 10, "bold"), bg="#f4a261", fg="#1d1e2c", padx=12, pady=6, cursor="hand2")
poga_sovakar.pack(side="left", padx=5)

# Poga kataloga statistikas parādīšanai (zila)
poga_statistika = tk.Button(pogu_ramis, text="📊 Statistika", command=paradit_statistiku, font=("Arial", 10, "bold"), bg="#457b9d", fg="white", padx=12, pady=6, cursor="hand2")
poga_statistika.pack(side="left", padx=5)

# Poga izvēlētā ieraksta dzēšanai (sarkana)
poga_dzest = tk.Button(pogu_ramis, text="🗑️ Dzēst", command=dzest_izveleto, font=("Arial", 10, "bold"), bg="#ef233c", fg="white", padx=12, pady=6, cursor="hand2")
poga_dzest.pack(side="left", padx=5)


# ==============================================================================
# 5. SADAĻA: PROGRAMMAS PALAIŠANA
# ==============================================================================
atjaunot_sarakstu()  # Pirmo reizi izsaucam funkciju, lai ekrānā ielādētos sākotnējie 4 ieraksti
logs.mainloop()      # Palaižam galveno grafiskā loga ciklu, kas uztur logu atvērtu un gaida klikšķus