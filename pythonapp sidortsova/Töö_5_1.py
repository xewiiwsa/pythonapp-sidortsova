#Ülesanne 3
#Aastaajad
def aastaaeg(kuu):
    if kuu == 12 or kuu == 1 or kuu == 2:
        return "talv"
    elif kuu >= 3 and kuu <= 5:
        return "kevad"
    elif kuu >= 6 and kuu <= 8:
        return "suvi"
    elif kuu >= 9 and kuu <= 11:
        return "sügis"
    else:
        return "Vale kuu"

print(aastaaeg(4))
print(aastaaeg(12))

#Ülesanne 4
#Keskmine arv
def keskmine(arvud):
    if len(arvud) == 0:
        return None
    return sum(arvud) / len(arvud)

print(keskmine([2, 4, 9]) )
print(keskmine([10, 20, 30]) )

#Ülesann 5
#Suurim ja väikseim

def min_max(arvud):
    if len(arvud) == 0:
        return None
    return min(arvud), max(arvud)

print(min_max([5, -2, 9]) )
print(min_max([10, 3, 7]) )

#ülesanne 9
#Tervitus
def tervitus(nimi, keel="et"):
    if keel == "et":
        return "Tere, " + nimi + "!"
    elif keel == "et":
        return "Hello, " + nimi + "!"
    else:
        return "Tundmatu keel"

print(tervitus("Mari") )

#Ülesanne 10
#Liigasta
def liigaasta(aasta):
    if aasta % 400 == 0:
        return True
    elif aasta % 100 == 0:
        return False
    elif aasta % 4 == 0:
        return True
    else:
        return False

print(liigaasta(2024) )
print(liigaasta(1900) )