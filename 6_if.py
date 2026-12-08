email = input("Enter your Email: ")

print("Du hast eingegeben: " + email)

if email == "willi@dhbw.de":
    # Wahr-Bock
    print("Willi eingeloggt")
elif email == "paul@dhbw.de":
    # Elif-BLock
    print("Paul ist eingeloggt")
else:
    #Flasch-Block
    print("Email falsch")

