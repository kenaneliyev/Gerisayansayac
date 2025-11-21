import time

saniye = int(input("Neçə saniyə geri saysın? "))

while saniye > 0:
    print(saniye)
    time.sleep(1)  # 1 saniyə gözlə
    saniye -= 1    # 1 azalt

print("Vaxt bitdi!")