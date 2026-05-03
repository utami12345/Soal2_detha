# Program Kasir Sederhana

total = 0
daftar_barang = []

# Input jumlah jenis barang
n = int(input("Masukkan jumlah jenis barang: "))

# Input data barang
for i in range(n):
    print(f"\nBarang ke-{i+1}")
    nama = input("Nama barang: ")
    jumlah = int(input("Jumlah: "))
    harga = int(input("Harga satuan: "))

    subtotal = jumlah * harga
    total += subtotal

    daftar_barang.append((nama, jumlah, harga, subtotal))

# Menentukan diskon
diskon = 0
if total >= 500000:
    diskon = 0.25
elif total >= 250000:
    diskon = 0.15
elif total >= 100000:
    diskon = 0.10

# Hitung potongan diskon
potongan = total * diskon
total_setelah_diskon = total - potongan

# Hitung pajak 11%
pajak = total_setelah_diskon * 0.11

# Total akhir
total_bayar = total_setelah_diskon + pajak

# Output struk
print("\n===== STRUK PEMBELIAN =====")
for barang in daftar_barang:
    print(f"{barang[0]} ({barang[1]} x {barang[2]}) = Rp {barang[3]}")

print(f"\nTotal: Rp {total}")
print(f"Diskon ({int(diskon*100)}%): -Rp {potongan}")
print(f"Setelah Diskon: Rp {total_setelah_diskon}")
print(f"Pajak (11%): Rp {pajak}")
print(f"Total Bayar: Rp {total_bayar}")