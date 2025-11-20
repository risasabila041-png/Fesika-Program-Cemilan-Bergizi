# Program Menu Makanan Bergizi Lengkap

# Data menu dan kalori
menu = {
    "sarapan": {
        "Oatmeal": 200,
        "Roti Gandum": 150,
        "Buah Segar": 80
    },
    "siang": {
        "Ayam Panggang": 250,
        "Nasi Merah": 220,
        "Sayur Sop": 90
    },
    "malam": {
        "Ikan Kukus": 230,
        "Salad Sayur": 150,
        "Smoothie": 120
    }
}

# Tampilan menu kategori
print("==== APLIKASI MENU MAKANAN BERGIZI ====")
print("Kategori Menu:")
print("1. Sarapan")
print("2. Siang")
print("3. Malam")
print("---------------------------------------")

# Input kategori
pilih_kategori = input("Pilih kategori (sarapan/siang/malam): ").lower()

# Cek kategori
if pilih_kategori in menu:
    print(f"\nMenu {pilih_kategori.capitalize()}:")
    for makanan, kal in menu[pilih_kategori].items():
        print(f"- {makanan} : {kal} kalori")
else:
    print("Kategori tidak tersedia.")
    exit()

# Input pilihan menu
pilihan = input("\nPilih makanan (pisahkan dengan koma): ").split(",")
total_kalori = 0

# Hitung total kalori
for p in pilihan:
    p = p.strip()
    if p in menu[pilih_kategori]:
        total_kalori+menu[pilih_kategori][p]
    else:
        print(f"Makanan '{p}' tidak ditemukan di kategori ini.")

# Output hasil
print("\n===== HASIL PERHITUNGAN =====")
print("Menu yang dipilih:")
for p in pilihan:
    print("- ", p.strip())

print(f"\nTotal Kalori: {total_kalori} kalori")
print("===================================")