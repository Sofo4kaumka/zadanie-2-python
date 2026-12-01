import random
import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


znamky = []
for i in range(60):
    znamky.append(random.randint(1, 5))


zoradene = sorted(znamky)
priemer = sum(znamky) / len(znamky)
minimum = min(znamky)
maximum = max(znamky)


def vypocitaj():
    try:
        cislo = float(pole.get().replace(",", "."))
    except ValueError:
        popis.config(text="Zadaj platné číslo!", fg="#c62828")
        return

    # Vzorec: vysledok = znamka * cislo
    vysledky = []
    for znamka in znamky:
        vysledky.append(znamka * cislo)

    popis.config(
        text="Priemer: " + str(round(priemer, 2))
        + "    •    Minimum: " + str(minimum)
        + "    •    Maximum: " + str(maximum)
        + "\nVzorec: znamka × " + str(cislo),
        fg="#294c3a"
    )

    graf.clear()
    cisla = list(range(1, 61))
    graf.plot(cisla, znamky, color="#2f8f6b", linewidth=2,
              marker="o", markersize=3, label="Originalne znamky")
    graf.plot(cisla, vysledky, color="#e89b3c", linewidth=2,
              marker="o", markersize=3, label="Vypocitane znamky")
    graf.set_title("Porovnanie znamok", fontsize=13, fontweight="bold")
    graf.set_xlabel("Ziak", fontsize=10)
    graf.set_ylabel("Hodnota")
    graf.legend(frameon=False)
    graf.grid(True, color="#e8e2d8", linestyle="--", linewidth=0.7)
    graf.set_facecolor("#fffdf9")
    kresba.patch.set_facecolor("#ffffff")
    kresba.tight_layout(pad=1.5)
    canvas.draw()


def zmen_koefficienta(hodnota):
    pole.delete(0, tk.END)
    pole.insert(0, hodnota)
    vypocitaj()


def tlacidlo_najazd(event):
    tlacidlo.config(bg="#266849")


def tlacidlo_odchod(event):
    tlacidlo.config(bg="#2f7d5a")



okno = tk.Tk()
okno.title("Projekt - Znamky")
okno.geometry("900x600")
okno.configure(bg="#f3efe7")
okno.minsize(700, 500)

nazov = tk.Label(
    okno,
    text="Analyza 60 znamok",
    font=("Segoe UI", 20, "bold"),
    bg="#f3efe7",
    fg="#294c3a"
)
nazov.pack(pady=(16, 8))

podnazov = tk.Label(
    okno,
    text="Prehlad znamok a ich vypocitanych hodnot",
    font=("Segoe UI", 10),
    bg="#f3efe7",
    fg="#718078"
)
podnazov.pack(pady=(0, 8))

ramec = tk.Frame(okno, bg="#ffffff", highlightthickness=1,
                 highlightbackground="#d5ccbd")
ramec.pack(pady=8, padx=24, fill="x")

text_pole = tk.Label(ramec, text="Zadaj cislo:", bg="#ffffff",
                     fg="#52645a", font=("Segoe UI", 10))
text_pole.grid(row=0, column=0, padx=(12, 6), pady=10)

pole = tk.Entry(ramec, width=12, font=("Segoe UI", 11),
                justify="center", relief="solid", bd=1)
pole.insert(0, "2")
pole.grid(row=0, column=1, padx=5, pady=10)

tlacidlo = tk.Button(
    ramec,
    text="Vypocitat",
    command=vypocitaj,
    bg="#2f7d5a",
    fg="white",
    activebackground="#266849",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    font=("Segoe UI", 10, "bold"),
    padx=14,
    pady=5
)
tlacidlo.grid(row=0, column=2, padx=(8, 12), pady=10)
tlacidlo.bind("<Enter>", tlacidlo_najazd)
tlacidlo.bind("<Leave>", tlacidlo_odchod)

posuvnik = tk.Scale(
    ramec,
    from_=0.5,
    to=5,
    resolution=0.5,
    orient="horizontal",
    showvalue=True,
    bg="#ffffff",
    fg="#52645a",
    troughcolor="#d4e8db",
    highlightthickness=0,
    length=300
)
posuvnik.grid(row=1, column=1, columnspan=2, sticky="w", padx=5, pady=(0, 8))
posuvnik.set(2)

popis = tk.Label(okno, text="", bg="#f3efe7", fg="#294c3a",
                 font=("Segoe UI", 10), justify="center")
popis.pack(pady=(8, 6))

graf_ramec = tk.Frame(okno, bg="#ffffff", highlightthickness=1,
                      highlightbackground="#d5ccbd")
graf_ramec.pack(fill="both", expand=True, padx=24, pady=(2, 18))

kresba = Figure(figsize=(8, 4), dpi=100)
kresba.patch.set_facecolor("#ffffff")
graf = kresba.add_subplot(111)
graf.set_facecolor("#fffdf9")
canvas = FigureCanvasTkAgg(kresba, master=graf_ramec)
canvas.get_tk_widget().pack(fill="both", expand=True, padx=8, pady=8)

posuvnik.config(command=zmen_koefficienta)
okno.bind("<Return>", lambda event: vypocitaj())
vypocitaj()
okno.mainloop()
