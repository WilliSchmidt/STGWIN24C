email = input("Enter your Email: ")

print("Du hast eingegeben: " + email)

if email == "willi@dhbw.de":
    # Wahr-Block
    print("Willi eingeloggt")
elif email == "paul@dhbw.de":
    # Elif-Block
    print("Paul ist eingeloggt")
else:
    #Falsch-Block
    print("Email falsch")

