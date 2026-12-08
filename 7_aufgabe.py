# Programmiere einen Taschenrechner, der folgende Operatoren unterstützt:
# +, -, *, /, **, //, %, <, >, <=, >=, ==, !=

# Eingabe und Ausgabe soll mit den Builtinfunktionen print() und input() funktionieren

a = input("Gib die erste Zahl ein: ")
a = float(a)
o = input("Gib den Operator ein: ")
b = input("Gib die zweite Zahl ein: ")
b = float(b)

if o == "+":
    print(a + b)
elif o == "-":
    print(a - b)
elif o == "*":
    print(a * b)
elif o == "/":
    print(a / b)
#...