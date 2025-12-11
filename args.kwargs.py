def yigindi(*son):

    jami = 0
    for son in son:
        jami += son
    return jami

print(yigindi(1, 2, 3, 10, 100, 1000))


def talaba(**malumotlar):
    print(f"Malumotlar: {malumotlar}")
    print(f"Turi: {type(malumotlar)}")
    print("\nTalaba to'liq ma'lumoti:")

    for kalit, qiymat in malumotlar.items():
        print(f"  {kalit}: {qiymat}")


talaba(ism="Ali", yosh=20, fakultet="IT", kurs=2)
print("\n" + "="*40 + "\n")
talaba(ism="Madina", yosh=19, manzio="Toshkent", telefon="+998901234567")