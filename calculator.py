def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Erreur : division par zéro"
    return a / b

def afficher_menu():
    print("\n=== CALCULATRICE PYTHON ===")
    print("1 - Addition")
    print("2 - Soustraction")
    print("3 - Multiplication")
    print("4 - Division")
    print("5 - Quitter")

def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "5":
            print("Merci d'avoir utilisé la calculatrice.")
            break

        if choix not in ["1", "2", "3", "4"]:
            print("Choix invalide.")
            continue

        try:
            a = float(input("Entrez le premier nombre : "))
            b = float(input("Entrez le second nombre : "))
        except:
            print("Erreur : veuillez entrer un nombre valide.")
            continue

        if choix == "1":
            print("Résultat :", addition(a, b))
        elif choix == "2":
            print("Résultat :", soustraction(a, b))
        elif choix == "3":
            print("Résultat :", multiplication(a, b))
        elif choix == "4":
            print("Résultat :", division(a, b))

if __name__ == "__main__":
    main()
