mass = {
    "G":57, "A":71, "S":87, "P":97, "V":99, "T":101, "C":103,
    "I":113, "L":113, "N":114, "D":115, "K":128, "Q":128,
    "E":129, "M":131, "H":137, "F":147, "R":156, "Y":163, "W":186
}

alphabet = list(mass.keys())

spectrum = [
    0, 57, 71, 87, 97, 99, 101, 113, 128,
    147, 156, 186, 242, 299, 355, 401,
    458, 555, 612, 698, 799, 856, 942,
    1041, 1098, 1185, 1232, 1322
]

parent_mass = max(spectrum)

def peptide_mass(peptide):
    return sum(mass[a] for a in peptide)

candidates = [""]

for k in range(1, 5):
    new_candidates = []

    for pep in candidates:
        for aa in alphabet:
            new_candidates.append(pep + aa)

    candidates = [
        p for p in new_candidates
        if peptide_mass(p) in spectrum and peptide_mass(p) <= parent_mass
    ]

    print(f"k = {k} survivors:", candidates)
