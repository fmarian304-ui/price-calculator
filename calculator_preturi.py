def adauga_serviciu(services):
    nume = input("Numele serviciului: ")
    try:
        pret = float(input("Preț pe unitate/ora (€): "))
        cantitate = float(input("Cantitate/Ore necesare: "))
    except ValueError:
        print("Trebuie să introduci numere valide!")
        return

    total = pret * cantitate
    services.append((nume, pret, cantitate, total))
    print(f"Serviciul '{nume}' a fost adăugat cu succes!\n")


def afiseaza_servicii(services):
    if not services:
        print("Nu ai adăugat niciun serviciu încă!")
        return

    print("\n=== Servicii Adăugate ===")
    for s in services:
        print(f"- {s[0]}: {s[2]} x {s[1]}€ = {s[3]:.2f}€")
    print()


def calculeaza_total(services):
    if not services:
        print("Nu ai servicii pentru calcul!")
        return

    subtotal = sum(s[3] for s in services)
    taxe = subtotal * 0.19  # TVA 19% (poate fi modificat)
    total = subtotal + taxe

    print("\n========== FACTURĂ ==========")
    for s in services:
        print(f"{s[0]} - {s[2]} x {s[1]}€ = {s[3]:.2f}€")

    print("--------------------------------")
    print(f"Subtotal: {subtotal:.2f}€")
    print(f"TVA 19%: {taxe:.2f}€")
    print(f"TOTAL: {total:.2f}€")
    print("================================\n")


def main():
    services = []

    while True:
        print("\n=== CALCULATOR DE PREȚURI ===")
        print("1. Adaugă serviciu")
        print("2. Arată servicii")
        print("3. Calculează total")
        print("4. Ieșire")

        optiune = input("Alege opțiunea (1-4): ")

        if optiune == "1":
            adauga_serviciu(services)
        elif optiune == "2":
            afiseaza_servicii(services)
        elif optiune == "3":
            calculeaza_total(services)
        elif optiune == "4":
            print("Ieșire... La revedere!")
            break
        else:
            print("Opțiune invalidă! Încearcă din nou.\n")


if __name__ == "__main__":
    main()
