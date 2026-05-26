hp_prices = [['samsung', 12000000], ['iphone', 15000000], ['xiaomi', 7000000], ['oppo', 9000000], ['vivo', 8000000], ['realme', 6000000]]

def display_menu():
    print("\nMenu:")
    print("1. Lihat seluruh data")
    print("2. Tambah data")
    print("3. Hapus data")
    print("4. Ubah harga")
    print("5. Hitung rata-rata harga")
    print("6. Keluar")
    
def lihat_data():
    print("\n Daftar Harga HP:")
    
    if not hp_prices:
        print("Data kosong")
        return
        
    for hp, harga in hp_prices:
        print(f"HP: {hp} | Harga: Rp. {harga:,}")

def tambah_data():
    print("\nTambah Data:")
    nama_hp = input("Masukkan nama HP: ").strip()
    
    if not nama_hp:
        print("Nama HP tidak boleh kosong!")
        return
        
    while True:
        try:
            harga_str = input("Masukkan harga HP (angka): ").strip()
            harga = int(harga_str)
            if harga < 0:
                print("Harga tidak boleh negatif!")
                continue
            break
        except ValueError:
            print("Input harga tidak valid. Harap masukkan angka.")
            
    hp_prices.append([nama_hp, harga])
    print("Data berhasil ditambahkan.")

def hapus_data():
    print("\nHapus Data:")
    if not hp_prices:
        print("Data kosong, tidak ada yang bisa dihapus.")
        return
        
    nama_hp = input("Masukkan nama HP yang ingin dihapus: ").strip().lower()
    
    for i in range(len(hp_prices)):
        if hp_prices[i][0].lower() == nama_hp:
            del hp_prices[i]
            print(f"Data HP '{nama_hp}' berhasil dihapus.")
            return
            
    print(f"Data HP '{nama_hp}' tidak ditemukan.")

def ubah_harga():
    print("\nUbah Harga:")
    if not hp_prices:
        print("Data kosong, tidak ada harga yang bisa diubah.")
        return
        
    nama_hp = input("Masukkan nama HP yang harganya ingin diubah: ").strip().lower()
    
    for i in range(len(hp_prices)):
        if hp_prices[i][0].lower() == nama_hp:
            while True:
                try:
                    harga_baru_str = input("Masukkan harga baru (angka): ").strip()
                    harga_baru = int(harga_baru_str)
                    if harga_baru < 0:
                        print("Harga tidak boleh negatif!")
                        continue
                    break
                except ValueError:
                    print("Input harga tidak valid. Harap masukkan angka.")
            
            hp_prices[i][1] = harga_baru
            print(f"Harga HP '{nama_hp}' berhasil diubah menjadi Rp. {harga_baru:,}")
            return
            
    print(f"Data HP '{nama_hp}' tidak ditemukan.")

def hitung_rata_rata():
    print("\nRata-rata Harga:")
    if not hp_prices:
        print("Data kosong, tidak bisa menghitung rata-rata.")
        return
        
    total_harga = sum(harga for _, harga in hp_prices)
    rata_rata = total_harga / len(hp_prices)
    print(f"Rata-rata harga dari {len(hp_prices)} HP adalah: Rp. {rata_rata:,.2f}")
        
def main():
    while True:
        display_menu()
        pilihan = input("Pilih Menu: ")
        
        if pilihan == '1':
            lihat_data()
        elif pilihan == '2':
            tambah_data()
        elif pilihan == '3':
            hapus_data()
        elif pilihan == '4':
            ubah_harga()
        elif pilihan == '5':
            hitung_rata_rata()
        elif pilihan == '6':
            print("Keluar")
            break
        else:
            print("Pilihan tidak valid")
            
if __name__ == "__main__":
    main()