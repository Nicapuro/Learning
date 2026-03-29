# mój pierwszy skrypt w Pythonie
imie = input("Jak masz na imię?")
wiek = int(input("Ile masz lat? "))

rok_docelowy = 2050
przyszly_wiek = wiek + (rok_docelowy - 2026)

print(f"Cześć {imie}!")
print(f"W roku {rok_docelowy} będziesz mieć {przyszly_wiek} lat. Nieźle!")

if przyszly_wiek >= 65:
    print("W 2050 będziesz już na zasłużonej emeryturze!")
else:
    print(f"W 2050 będzie jeszcze w sile wieku! Zostało Ci {65 - przyszly_wiek} lat do emerytury.")