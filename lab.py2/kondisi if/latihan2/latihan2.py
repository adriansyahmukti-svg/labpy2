print("Program mengurutkan data (dari terkecil ke terbesar)")
A = int(input("Masukkan Bilangan ke-1: "))
B = int(input("Masukkan Bilangan ke-2: "))
C = int(input("Masukkan Bilangan ke-3: "))

if A <= B and A <= C:
    terkecil = A
    if B <= C:
        tengah = B
        terbesar = C
    else:
        tengah = C
        terbesar = B
elif B <= A and B <= C:
    terkecil = B
    if A <= C:
        tengah = A
        terbesar = C
    else:
        tengah = C
        terbesar = A
else:
    terkecil = C
    if A <= B:
        tengah = A
        terbesar = B
    else:
        tengah = B
        terbesar = A

print("-" * 30)
print("Urutan bilangan:", terkecil, tengah, terbesar)

input("Tekan Enter untuk keluar...")
