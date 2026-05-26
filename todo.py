
def tampilkan_tugas(data_tugas):
    if not data_tugas:
        print("\nBelum ada tugas.\n")
        return

    print("\n=== DAFTAR TUGAS ===")
    for i, tugas in enumerate(data_tugas, start=1):
        status = "Selesai" if tugas["selesai"] else "Belum"
        deadline = tugas["deadline"] if tugas["deadline"] else "-"
        print(f"{i}. {tugas['judul']} | Deadline: {deadline} | Status: {status}")
    print()


def tambah_tugas(data_tugas):
    judul = input("Masukkan judul tugas: ").strip()
    if not judul:
        print("Judul tidak boleh kosong.\n")
        return

    deadline = input("Masukkan deadline: ").strip()
    data_tugas.append(
        {
            "judul": judul,
            "deadline": deadline,
            "selesai": False,
        }
    )
    print("Tugas berhasil ditambahkan.\n")


def tandai_selesai(data_tugas):
    tampilkan_tugas(data_tugas)
    if not data_tugas:
        return

    pilihan = input("Nomor tugas yang selesai: ").strip()
    if not pilihan.isdigit():
        print("Input harus angka.\n")
        return

    index = int(pilihan) - 1
    if index < 0 or index >= len(data_tugas):
        print("Nomor tugas tidak valid.\n")
        return

    data_tugas[index]["selesai"] = True
    print("Tugas ditandai selesai.\n")


def hapus_tugas(data_tugas):
    tampilkan_tugas(data_tugas)
    if not data_tugas:
        return

    pilihan = input("Nomor tugas yang dihapus: ").strip()
    if not pilihan.isdigit():
        print("Input harus angka.\n")
        return

    index = int(pilihan) - 1
    if index < 0 or index >= len(data_tugas):
        print("Nomor tugas tidak valid.\n")
        return

    tugas = data_tugas.pop(index)
    print(f"Tugas '{tugas['judul']}' dihapus.\n")


def main():
    data_tugas = []

    while True:
        print("=== TODO LIST ===")
        print("1. Lihat tugas")
        print("2. Tambah tugas")
        print("3. Tandai tugas selesai")
        print("4. Hapus tugas")
        print("5. Keluar")

        menu = input("Pilih menu (1-5): ").strip()
        print()

        if menu == "1":
            tampilkan_tugas(data_tugas)
        elif menu == "2":
            tambah_tugas(data_tugas)
        elif menu == "3":
            tandai_selesai(data_tugas)
        elif menu == "4":
            hapus_tugas(data_tugas)
        elif menu == "5":
            print("Program selesai.")
            break
        else:
            print("Menu tidak valid.\n")


if __name__ == "__main__":
    main()
