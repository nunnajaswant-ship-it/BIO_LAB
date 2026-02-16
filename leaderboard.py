import itertools

# full monoisotopic amino acid masses
mass = {
    "G":57, "A":71, "S":87, "P":97, "V":99, "T":101, "C":103,
    "I":113, "L":113, "N":114, "D":115, "K":128, "Q":128,
    "E":129, "M":131, "H":137, "F":147, "R":156, "Y":163, "W":186
}

alphabet = list(mass.keys())

# example experimental spectrum
spectrum = [0, 57, 71, 87, 97, 128, 147, 186, 215, 244, 300]

# precursor mass (target mass of peptide)
precursor_mass = max(spectrum)

K = 5   # leaderboard size (top K peptides kept)

def peptide_mass(peptide):
    return sum(mass[a] for a in peptide)

def linear_spectrum(peptide):
    prefix = [0]
    for i in range(len(peptide)):
        prefix.append(prefix[-1] + mass[peptide[i]])
    return prefix

def score(peptide, spectrum):
    theo = linear_spectrum(peptide)
    score = 0
    used = spectrum.copy()
    for p in theo:
        if p in used:
            score += 1
            used.remove(p)
    return score

leaderboard = [""]

best_peptide = ""
best_score = 0

while leaderboard:
    new_leaderboard = []
    
    # expand
    for pep in leaderboard:
        for aa in alphabet:
            new_leaderboard.append(pep + aa)
    
    leaderboard = []
    
    for pep in new_leaderboard:
        pm = peptide_mass(pep)
        
        if pm == precursor_mass:
            sc = score(pep, spectrum)
            if sc > best_score:
                best_score = sc
                best_peptide = pep
        
        if pm <= precursor_mass:
            leaderboard.append(pep)
    
    # trim leaderboard to top K
    leaderboard_scores = [(pep, score(pep, spectrum)) for pep in leaderboard]
    leaderboard_scores.sort(key=lambda x: x[1], reverse=True)
    
    leaderboard = [pep for pep,_ in leaderboard_scores[:K]]

print("Best peptide:", best_peptide)
print("Best score:", best_score)
