bilangan = []
for i in range(1, 5):
    bilangan.append(int(input(f"Masukkan bilangan ke-{i}: ")))
terbesar = max(bilangan)
print("-" * 30)
print(f"Bilangan terbesar dari {bilangan} adalah: {terbesar}")
