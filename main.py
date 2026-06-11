import operasi

def menu_aritmatika():
    print("--- SUB-MENU ARITMATIKA ---")
    print("1. Penjumlahan")
    print("2. Perpangkatan")
    print("3. Perkalian")
    pilihan = input("Pilih operasi (1-3): ")
    
    if pilihan in ['1', '2', '3']:
        a = float(input("Masukkan bilangan pertama: "))
        b = float(input("Masukkan bilangan kedua: "))
        
        if pilihan == '1':
            print("Hasil:", operasi.penjumlahan(a, b))
        elif pilihan == '2':
            print("Hasil:", operasi.perpangkatan(a, b))
        elif pilihan == '3':
            print("Hasil:", operasi.perkalian(a, b))
    else:
        print("Pilihan sub-menu tidak valid!")

def menu_konversi():
    print("--- SUB-MENU KONVERSI ---")
    print("1. CM to M")
    print("2. M to CM")
    pilihan = input("Pilih operasi (1-2): ")
    
    if pilihan in ['1', '2']:
        nilai = float(input("Masukkan bilangan desimal: "))
        
        if pilihan == '1':
            print("Hasil:", operasi.cm_ke_m(nilai), "M")
        elif pilihan == '2':
            print("Hasil:", operasi.m_ke_cm(nilai), "CM")
    else:
        print("Pilihan sub-menu tidak valid!")

def menu_ubah_bilangan():
    print("--- SUB-MENU UBAH BILANGAN ---")
    print("1. Desimal to Biner")
    print("2. Desimal to Oktal")
    print("3. Desimal to Hexadesimal")
    pilihan = input("Pilih operasi (1-3): ")
    
    if pilihan in ['1', '2', '3']:
        nilai = float(input("Masukkan bilangan desimal: "))
        
        if pilihan == '1':
            print("Hasil Biner:", operasi.desimal_ke_biner(nilai))
        elif pilihan == '2':
            print("Hasil Oktal:", operasi.desimal_ke_oktal(nilai))
        elif pilihan == '3':
            print("Hasil Hexadesimal:", operasi.desimal_ke_hexadesimal(nilai))
    else:
        print("Pilihan sub-menu tidak valid!")

def menu_utama():
    while True:
        print("=========================")
        print("       MENU UTAMA        ")
        print("=========================")
        print("1. Aritmatika")
        print("2. Konversi")
        print("3. Ubah Bilangan")
        print("4. Keluar")
        print("=========================")
        
        pilihan = input("Masukkan pilihan Anda (1-4): ")
        
        if pilihan == '1':
            menu_aritmatika()
        elif pilihan == '2':
            menu_konversi()
        elif pilihan == '3':
            menu_ubah_bilangan()
        elif pilihan == '4':
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("\nPilihan tidak valid! Silakan masukkan angka 1 sampai 4.")

if __name__ == "__main__":
    menu_utama()