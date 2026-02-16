def mass(formula):
    weights = {
        "H": 1,
        "C": 12,
        "O": 16,
        "N": 14
    }
    total_mass = 0
    i = 0
    n = len(formula)
    while i < n:
        element = formula[i]
        i += 1
        num = ""
        while i < n and formula[i].isdigit():
            num += formula[i]
            i += 1
        if num == "":
            count = 1
        else:
            count = int(num)
        total_mass += weights[element] * count
    return total_mass

user_formula = input("Enter chemical formula: ")
print("Molecular mass =", mass(user_formula))
