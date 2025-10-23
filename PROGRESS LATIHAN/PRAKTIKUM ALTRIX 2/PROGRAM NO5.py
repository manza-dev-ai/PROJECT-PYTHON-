my_var = float(input("Masukan my_var :"))

if (my_var % 2):                  # 1️⃣ apakah my_var ganjil?
    if (my_var**3 != 27):         # 2️⃣ apakah pangkat tiganya bukan 27?
        my_var = my_var + 4       # A
    else:
        my_var /= 1.5             # B
else:                             # kalau genap
   if my_var <= 10:               # 3️⃣ apakah <= 10?
      my_var *= 2                 # C
   else:
      my_var -= 2                 # D

print(my_var)
#A: Ganjil tapi bukan 3

#B: Tepat 3

#C: Genap ≤ 10

#D: Genap > 10