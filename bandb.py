mass = {
    "G":57, "A":71, "S":87, "P":97, "V":99, "T":101, "C":103,
    "I":113, "L":113, "N":114, "D":115, "K":128, "Q":128,
    "E":129, "M":131, "H":137, "F":147, "R":156, "Y":163, "W":186
}

alphabet = list(mass.keys())

spectrum = [0, 57, 71, 87, 97, 113, 128, 147, 186, 200, 215, 244, 300, 357, 401]

def peptide_mass(p):
    return sum(mass[a] for a in p)

candidates = [""]
newpep = 0
while(peptide_mass(newpep)!=max(spectrum)):
    for k in range(1, 6):
        new_candidates = []
        for pep in candidates:
            for aa in alphabet:
                newpep = pep + aa
                if peptide_mass(newpep) not in spectrum:
                    continue  # prune branch
                new_candidates.append(newpep)
                print(f"k={k} survivors:", new_candidates)
                candidates = new_candidates

