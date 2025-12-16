
#When you create a python file you always end it with .py: __Name__.py

"""
PYTHON SYNTAKSFEJL OG NEMME TRICKS
===================================

En guide til de mest almindelige syntaksfejl og simple tricks der gør livet lettere.
"""

# ============================================================================
# SYNTAKSFEJL - DE MEST ALMINDELIGE
# ============================================================================

# FEJL 1: Glemmer kolon (:) efter if, for, while, def, class
# ----------------------------------------------------------
"""
# INCORRECT names (will cause errors)
# 2name = "Error"        # Can't start with number
# first-name = "Error"   # Can't use hyphens
# first name = "Error"   # Can't have spaces
# class = "Error"        # Can't use keywords

# FORKERT:
if x > 5
    print("større end 5")

for i in range(10)
    print(i)

def min_funktion()
    return 42

# RIGTIGT:
if x > 5:
    print("større end 5")

for i in range(10):
    print(i)

def min_funktion():
    return 42
"""

# FEJL 2: Blander = og == sammen
# ------------------------------
"""
# FORKERT:
if x = 5:  # = er assignment, ikke sammenligning!
    print("x er 5")

# RIGTIGT:
if x == 5:  # == er sammenligning
    print("x er 5")

# Husk:
# = betyder "sæt værdien til"
# == betyder "er lig med?"
"""

# FEJL 3: Glemmer parenteser ved funktionskald
# --------------------------------------------
"""
# FORKERT:
print "Hej"  # Python 2 syntaks, virker ikke i Python 3!
len liste    # Mangler parenteser

# RIGTIGT:
print("Hej")
len(liste)
"""

# FEJL 4: Forkert indrykning (Indentation)
# ----------------------------------------
"""
# FORKERT:
def min_funktion():
print("Dette virker ikke")  # For lidt indrykning
    
if True:
        print("Dette")  # 2 gange tabs mellemrum
    print("og dette")   # tabs - inkonsistent!

# RIGTIGT:
def min_funktion():
    print("Dette virker")  # tabs (standard)
    
if True:
    print("Dette")     # tabs
    print("og dette")  # tabs - konsistent!

# TIP: Brug altid 4 mellemrum, IKKE tabs
"""

# FEJL 5: Glemmer at lukke parenteser, brackets eller quotes
# ----------------------------------------------------------
"""
# FORKERT:
liste = [1, 2, 3, 4
print(liste)

tekst = "Hej med dig
print(tekst)

resultat = (10 + 20 * 5
print(resultat)

# RIGTIGT:
liste = [1, 2, 3, 4]  # Husk at lukke ]
print(liste)

tekst = "Hej med dig"  # Husk at lukke "
print(tekst)

resultat = (10 + 20) * 5  # Husk at lukke )
print(resultat)
"""

# FEJL 6: Bruger reserved keywords som variabelnavne
# --------------------------------------------------
"""
# FORKERT:
class = "Python101"  # 'class' er et keyword!
for = 10
def = "definition"
if = True

# RIGTIGT:
klasse = "Python101"
antal = 10
definition = "definition"
betingelse = True

# Reserved keywords du IKKE må bruge:
# and, as, assert, break, class, continue, def, del, elif, else, except,
# False, finally, for, from, global, if, import, in, is, lambda, None,
# nonlocal, not, or, pass, raise, return, True, try, while, with, yield
"""

# FEJL 7: Glemmer komma mellem elementer
# --------------------------------------
"""
# FORKERT:
liste = [1, 2, 3 4, 5]  # Mangler komma mellem 3 og 4
person = {"navn": "Anna" "alder": 30}  # Mangler komma

# RIGTIGT:
liste = [1, 2, 3, 4, 5]
person = {"navn": "Anna", "alder": 30}
"""

# FEJL 8: Forkert brug af quotes
# ------------------------------
"""
# FORKERT:
tekst = 'Han sagde "Hej" til mig'  # Blandede quotes problemer
tekst = "Det's en fejl"  # Apostrof afslutter string for tidligt


# RIGTIGT - Metode: Escape quotes
tekst = "Han sagde \"Hej\" til mig"
tekst = 'Det\'s en fejl'

"""

# RIGTIGT - Metode: Triple quotes for lange tekster
tekst = """Dette er en lang tekst
med flere linjer
og både 'single' og "double" quotes virker fint her!
"""
"""

# FEJL 9: += vs = + (forkert opdatering af variable)
# --------------------------------------------------
"""
# Forkert forståelse:
x = 5
x = + 3  # Dette sætter x til 3, ikke 8!
print(x)  # 3

# RIGTIGT:
x = 5
x = x + 3  # x er nu 8
# ELLER endnu bedre:
x += 3     # Kortere version af x = x + 3
print(x)   # 8

# Virker også med:
x -= 3  # x = x - 3
x *= 3  # x = x * 3
x /= 3  # x = x / 3
"""

# FEJL 10: Glemmer at konvertere input()
# --------------------------------------
"""
# FORKERT:
alder = input("Hvad er din alder? ")
naeste_aar = alder + 1  # FEJL! input() returnerer string

# RIGTIGT:
alder = int(input("Hvad er din alder? "))
naeste_aar = alder + 1  # Nu virker det!

# Eller:
alder_str = input("Hvad er din alder? ")
alder = int(alder_str)
naeste_aar = alder + 1
"""

# ============================================================================
# SIMPLE TRICKS DER GØR LIVET LETTERE
# ============================================================================

# TRICK 1: Print flere ting på én linje
# -------------------------------------
navn = "Anna"
alder = 25
by = "København"

print(navn, alder, by)  # Anna 25 København
print(navn, alder, by, sep=" | ")  # Anna | 25 | København
print(navn, end=" ")  # Undgå newline
print("fra", by)  # Anna fra København (på samme linje)

# TRICK 2: Swap to værdier uden temporary variabel
# ------------------------------------------------
a = 5
b = 10
# I stedet for:
# temp = a
# a = b
# b = temp

# Brug bare:
a, b = b, a  # Nu er a=10 og b=5

# TRICK 3: Multiple assignment
# ----------------------------
x = y = z = 0  # Sæt alle til samme værdi
a, b, c = 1, 2, 3  # Sæt forskellige værdier

# TRICK 4: Check om noget er i en liste/string
# --------------------------------------------
if "a" in "banana":
    print("'a' findes i 'banana'")

if 5 in [1, 2, 3, 4, 5]:
    print("5 er i listen")

if 10 not in [1, 2, 3]:
    print("10 er IKKE i listen")

# TRICK 5: Få både index og værdi med enumerate()
# -----------------------------------------------
frugter = ["æble", "banan", "appelsin"]

# I stedet for:
for i in range(len(frugter)):
    print(f"{i}: {frugter[i]}")

# Brug:
for i, frugt in enumerate(frugter):
    print(f"{i}: {frugt}")

# Eller start fra 1 i stedet for 0:
for i, frugt in enumerate(frugter, start=1):
    print(f"{i}: {frugt}")

# TRICK 6: Join liste til string
# ------------------------------
ord = ["Hej", "med", "dig"]

# I stedet for:
resultat = ""
for ord_element in ord:
    resultat += ord_element + " "

# Brug:
resultat = " ".join(ord)  # "Hej med dig"
resultat = "-".join(ord)  # "Hej-med-dig"
resultat = "".join(ord)   # "Hejmeddig"

# TRICK 7: Split string til liste
# -------------------------------
tekst = "Hej med dig"
ord = tekst.split()  # ["Hej", "med", "dig"]

csv = "Anna,25,København"
data = csv.split(",")  # ["Anna", "25", "København"]

# TRICK 8: Strip whitespace fra strings
# -------------------------------------
tekst = "   hej   "
print(tekst.strip())   # "hej" (fjerner begge sider)
print(tekst.lstrip())  # "hej   " (fjerner venstre)
print(tekst.rstrip())  # "   hej" (fjerner højre)

# TRICK 9: Default værdi med or
# -----------------------------
navn = None
display_navn = navn or "Gæst"  # Hvis navn er None/False/0/"", brug "Gæst"
print(display_navn)  # "Gæst"

# TRICK 10: Ternary operator (inline if-else)
# ------------------------------------------
# I stedet for:
if alder >= 18:
    status = "voksen"
else:
    status = "barn"

# Brug:
status = "voksen" if alder >= 18 else "barn"

# TRICK 11: List slicing
# ---------------------
tal = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(tal[2:5])    # [2, 3, 4] - fra index 2 til 5 (ikke inklusiv)
print(tal[:3])     # [0, 1, 2] - fra start til index 3
print(tal[5:])     # [5, 6, 7, 8, 9] - fra index 5 til slut
print(tal[-3:])    # [7, 8, 9] - sidste 3 elementer
print(tal[::2])    # [0, 2, 4, 6, 8] - hvert 2. element
print(tal[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] - vend om!

# TRICK 12: F-strings for nem formatering (Python 3.6+)
# ----------------------------------------------------
navn = "Anna"
alder = 25
print(f"Hej, jeg hedder {navn} og er {alder} år")

# Med udtryk:
print(f"Næste år er jeg {alder + 1} år")

# Med formatering:
pi = 3.14159
print(f"Pi er cirka {pi:.2f}")  # Pi er cirka 3.14

# TRICK 13: Undersøg type af variabel
# -----------------------------------
x = 42
print(type(x))  # <class 'int'>

y = "hej"
print(type(y))  # <class 'str'>

# Check type:
if isinstance(x, int):
    print("x er et heltal")

# TRICK 14: Få hjælp i Python
# ---------------------------
help(print)     # Vis dokumentation for print
help(str.split) # Vis dokumentation for split metode
dir(str)        # Vis alle metoder på string objekter

# TRICK 15: List comprehension (korte, smarte loops)
# -------------------------------------------------
# I stedet for:
kvadrater = []
for i in range(10):
    kvadrater.append(i ** 2)

# Brug:
kvadrater = [i ** 2 for i in range(10)]

# Med betingelse:
lige_tal = [i for i in range(20) if i % 2 == 0]

# ============================================================================
# DEBUGGING TRICKS
# ============================================================================

# DEBUG 1: Print variable under udvikling
# ---------------------------------------
def beregn(x, y):
    resultat = x * y + 10
    print(f"DEBUG: x={x}, y={y}, resultat={resultat}")  # Debug print
    return resultat

# DEBUG 2: Brug assert til at tjekke antagelser
# ---------------------------------------------
def divider(a, b):
    assert b != 0, "b må ikke være 0!"  # Program stopper hvis b er 0
    return a / b

# DEBUG 3: Try-except til at fange fejl
# -------------------------------------
try:
    tal = int(input("Indtast et tal: "))
    resultat = 100 / tal
    print(f"Resultat: {resultat}")
except ValueError:
    print("Det var ikke et gyldigt tal!")
except ZeroDivisionError:
    print("Du kan ikke dividere med 0!")
except Exception as e:
    print(f"Der skete en fejl: {e}")

# ============================================================================
# HURTIG REFERENCE
# ============================================================================

"""
"""
HUSK:
- Brug altid : efter if, for, while, def, class
- Brug == til sammenligning, = til assignment
- Brug 4 mellemrum til indrykning (ikke tabs)
- input() returnerer ALTID string - konverter med int() eller float()
- Luk altid dine parenteser [], {}, (), "", ''
- Brug ikke reserved keywords som variabelnavne

NYTTIGE FUNKTIONER:
- len(x)       - længde af liste/string
- type(x)      - find type af x
- str(x)       - konverter til string
- int(x)       - konverter til integer
- float(x)     - konverter til decimal
- list(x)      - konverter til liste
- sorted(x)    - returner sorteret version
- max(x)       - find største værdi
- min(x)       - find mindste værdi
- sum(x)       - sum af tal i liste
- range(n)     - generer tal fra 0 til n-1
- enumerate(x) - få både index og værdi

NYTTIGE STRING METODER:
- .lower()     - konverter til små bogstaver
- .upper()     - konverter til store bogstaver
- .strip()     - fjern whitespace
- .split()     - opdel til liste
- .join()      - saml liste til string
- .replace(a, b) - erstat a med b
- .startswith() - tjek om string starter med
- .endswith()  - tjek om string slutter med
"""

# ============================================================================
# EKSEMPEL PROGRAM DER BRUGER TRICKS
# ============================================================================

def eksempel_program():
    """Et simpelt program der demonstrerer flere tricks"""
    
    print("=== FRUGT PROGRAM ===")
    
    # Input med fejlhåndtering
    try:
        antal = int(input("Hvor mange frugter vil du indtaste? "))
    except ValueError:
        print("Ugyldigt tal! Bruger 3 som standard.")
        antal = 3
    
    # Indsaml data med enumerate
    frugter = []
    for i in range(antal):
        frugt = input(f"Frugt {i+1}: ").strip().lower()
        if frugt:  # Kun tilføj hvis ikke tom
            frugter.append(frugt)
    
    # Vis resultater med forskellige tricks
    print(f"\nDu indtastede {len(frugter)} frugter:")
    
    for i, frugt in enumerate(frugter, start=1):
        print(f"{i}. {frugt.capitalize()}")
    
    # Join og vis
    print(f"\nAlle frugter: {', '.join(frugter)}")
    
    # Check om specifik frugt er der
    soeg = "æble"
    if soeg in frugter:
        print(f"\n✓ {soeg} er i listen!")
    else:
        print(f"\n✗ {soeg} er ikke i listen")
    
    return frugter

