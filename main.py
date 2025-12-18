import requests
from prettytable import PrettyTable
from concurrent.futures import ThreadPoolExecutor


def tampilkan_detail_pokemon(identifier):
    url = f"https://pokeapi.co/api/v2/pokemon/{identifier}"
    response = requests.get(url)

    if response.status_code != 200:
        print("Pokemon tidak ditemukan!\n")
        return

    data = response.json()

    nama = data['name']
    nomor = data['id']
    tinggi = data['height']
    berat = data['weight']
    kekuatan = ", ".join(
        tipe['type']['name'] for tipe in data['types']
    )

    table = PrettyTable()
    table.field_names = ["No", "Nama Pokemon", "Tinggi", "Berat", "Kekuatan"]
    table.add_row([nomor, nama, tinggi, berat, kekuatan])

    print(table)
    print()



def ambil_detail_pokemon(pokemon):
    detail_response = requests.get(pokemon['url'])
    detail_data = detail_response.json()

    tinggi = detail_data['height']
    berat = detail_data['weight']
    kekuatan = ", ".join(
        tipe['type']['name'] for tipe in detail_data['types']
    )

    return {
        "name": pokemon['name'],
        "height": tinggi,
        "weight": berat,
        "types": kekuatan
    }


def urutkan_nama_pokemon(limit=10):
    url = f"https://pokeapi.co/api/v2/pokemon?limit={limit}"
    response = requests.get(url)

    if response.status_code != 200:
        print("Gagal mengambil data pokemon!\n")
        return

    data = response.json()
    daftar_pokemon = sorted(data['results'], key=lambda x: x['name'])

    # Ambil detail secara paralel
    with ThreadPoolExecutor(max_workers=5) as executor:
        hasil_detail = list(executor.map(ambil_detail_pokemon, daftar_pokemon))

    table = PrettyTable()
    table.field_names = ["No", "Nama Pokemon", "Tinggi", "Berat", "Kekuatan"]

    for i, pokemon in enumerate(hasil_detail, start=1):
        table.add_row([
            i,
            pokemon['name'],
            pokemon['height'],
            pokemon['weight'],
            pokemon['types']
        ])

    print(table)
    print()



# ================== PROGRAM UTAMA ==================

while True:
    print("MENU")
    print("1. Cari Pokemon (Nama atau Nomor)")
    print("2. Tampilkan & Urutkan Nama Pokemon (A-Z)")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ")
    print()

    if pilihan == "1":
        identifier = input("Masukkan nama atau nomor pokemon: ").lower()
        tampilkan_detail_pokemon(identifier)

    elif pilihan == "2":
        jumlah = int(input("Tampilkan berapa pokemon?: "))
        urutkan_nama_pokemon(jumlah)

    elif pilihan == "3":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!\n")
