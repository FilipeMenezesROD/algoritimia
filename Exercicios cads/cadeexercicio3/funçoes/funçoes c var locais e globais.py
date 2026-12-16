from statistics import mean


def media(*notas):
    if not notas:
        print("A lista não tem notas.")
        return

    resultado = mean(notas)
    print(f"A média das notas dá {resultado}")
    print(f"A lista tem {len(notas)} notas.")


media(14, 15, 17, 18, 19)
media(14, 15, 17)
media(14, 15, 17, 18, 19, 20, 12, 13) 