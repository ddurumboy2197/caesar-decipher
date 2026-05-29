def deshifrovka(shifrlangan_matn, shift):
    ochilgan_matn = ""
    for simvol in shifrlangan_matn:
        if simvol.isalpha():
            if simvol.isupper():
                ochilgan_matn += chr((ord(simvol) - 65 - shift) % 26 + 65)
            else:
                ochilgan_matn += chr((ord(simvol) - 97 - shift) % 26 + 97)
        else:
            ochilgan_matn += simvol
    return ochilgan_matn

shifrlangan_matn = "Khoor Wklv Zruog"
shift = 3
ochilgan_matn = deshifrovka(shifrlangan_matn, shift)
print(ochilgan_matn)
