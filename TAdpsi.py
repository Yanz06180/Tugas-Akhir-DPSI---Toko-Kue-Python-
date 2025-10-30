import mysql.connector as connection
#getpass berguna agar saat input password, menjadi bulet bulet
import getpass
import random
import datetime


mydb = connection.connect(
    host="localhost",
    user="root",
    passwd="",
    database="db_toko_kue"
)

cursor = mydb.cursor()
mydb2 = connection.connect(
    host="localhost",
    user="root",
    passwd="",
    database="db_atm"
)

#fungsi tampil_data_barang
def tampil_data_barang():
    print()
    print("=" * 153)
    print("Toko Kue Budi".center(153))
    print("=" * 153)
    
    #dibawah ini {:<15}, dan seterusnya berfungi untukk mencetak spasi, dan .format(kodeproduk, dan seterusnya) untuk print
    print("{:<15} {:<25} {:<20} {:<15} {:<15} {:<20} {:<15}".format("kode_produk", "nama_produk", "deskripsi_produk", "harga", "stok", "tanggal_produksi", "tanggal_kedaluwarsa"))

    #query dibawah untuk memilih tbl_produk dalam database.
    query = "SELECT * FROM tbl_produk"
    
    #cursor.execute, berfungsi untuk mengeksekusi query
    cursor.execute(query)
    result = cursor.fetchall()
    
    #for dibawh
    for data_barang in result:
        id_produk, nama_produk, deskripsi_produk, harga, stok, tanggal_produksi, tanggal_kedaluwarsa = data_barang
        print("{:<15} {:<25} {:<20} {:<15} {:<15} {:<20} {:<15}".format(id_produk, nama_produk, deskripsi_produk, harga, stok, tanggal_produksi, tanggal_kedaluwarsa))

#fungsi tambah data, dan seterusnya kebawah
def tambah_data():
    kode_produk = int(input("Masukan Kode produk: "))
    nama_produk = input("Masukkan nama produk: ")
    deskripsi_produk = input("Masukkan deskripsi produk: ")
    harga = input("Masukkan harga barang: ")
    stok = input("Masukkan jumlah stok: ")
    tanggal_produksi = input("Masukkan tanggal produksi: ")
    tanggal_kedaluwarsa = input("Masukkan tanggal kadaluwarsa: ")
    
    #query dibawah ini, insert into tbl_produk, itu untuk memasukkan data" inputan diatas ke dalam tbl_produk
    query = "INSERT INTO tbl_produk (id_produk, nama_produk, deskripsi_produk, harga, stok, tanggal_produksi, tanggal_kedaluwarsa) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    
    #values untuk, menyimpan nilai input" an diatas
    values = (kode_produk, nama_produk, deskripsi_produk, harga, stok, tanggal_produksi, tanggal_kedaluwarsa)
    
    cursor.execute(query, values)
    mydb.commit()
    print("Data berhasil ditambahkan")

def cash(total_harga):
    print("\n--- Metode Pembayaran: Tunai ---")
    while True:
        try:
            tunai = float(input("Silahkan masukkan jumlah uang Anda: "))
            if tunai >= total_harga:
                kembalian = tunai - total_harga
                print(f"Pembayaran berhasil. Kembalian Anda: Rp {kembalian}")
                break
            else:
                kekurangan = total_harga - tunai
                print(f"Uang Anda kurang sebesar Rp {kekurangan}. Silahkan masukkan jumlah yang tepat.")
        except ValueError:
            print("Input tidak valid. Silahkan masukkan angka.")
    
def atm():
    while True:
        inputatm = input("Silahkan masukkan id atm anda: ")
        query_cek = "SELECT * FROM tb_user WHERE id_user = %s"
        cursor.execute(query_cek, (inputatm,))
        result_cek = cursor.fetchone()
    
        if result_cek:
            pinatm = input("Silahkan masukkan pin atm anda: ")
            query_cek = "SELECT * FROM tb_user where password = %s"
            cursor.execute(query_cek, (pinatm,))
            result_cek = cursor.fetchone()
            if result_cek:
                #nanti code buat bayar dari atm
                print("Terima Kasih, Transaksi Anda Sudah Terbayar")
                break
            else:
                print("Password anda Salah")
                continue
        else:
            print("Akun Anda Tidak Ditemukan, Silahkan Coba Lagi")
            continue
     
def update_stock():
    kode_lama = input("Masukkan kode produk yang ingin diubah datanya: ")
    query_cek = "SELECT * FROM tbl_produk WHERE id_produk = %s"
    values_cek = (kode_lama,)
    cursor.execute(query_cek, values_cek)
    result_cek = cursor.fetchone()
    
    #if result  berfungsi untuk, jika data barang ditemukan, maka akan berlanjut ke if dibawah ini
    if result_cek:
        kode_baru = input("Masukkan kode produk baru: ")
        nama_baru = input("Masukkan nama produk baru: ")
        deskripsi_baru = input("Masukkan deskripsi baru: ")
        harga_baru = input("Masukkan harga produk baru: ")
        stok_baru = input("Masukkan stok baru: ")
        tanggal_produksi_baru = input("Masukkan tanggal produksi baru: ")
        tanggal_kedaluwarsa_baru = input("Masukkan tanggal kedaluwarsa baru: ")
        query = "UPDATE tbl_produk SET id_produk = %s, nama_produk = %s, deskripsi_produk = %s, harga = %s, stok = %s, tanggal_produksi = %s, tanggal_kedaluwarsa = %s WHERE id_produk = %s"
        values = (kode_baru, nama_baru, deskripsi_baru, harga_baru, stok_baru, tanggal_produksi_baru, tanggal_kedaluwarsa_baru, kode_lama)
        cursor.execute(query, values)
        mydb.commit()
        print("Data produk berhasil diperbaharui")
        
    #else berfungsi jika data tidak  ditemukan, maka akan menampilkan pesan dibawah ini
    else:
        print("Produk tidak ditemukan")

def hapus_stock():
    kode_barang = int(input("Masukkan kode barang yang akan dihapus: "))
    
    #delete from.... dibawah berfungsi untuk menghapus data yang ada didalam tabel
    query = "DELETE FROM tbl_produk WHERE id_produk = %s"
    values = (kode_barang,)
    cursor.execute(query, values)
    mydb.commit()
    print("Data Berhasil dihapus!")

def login_membership():
    id_pelanggan = input("Masukkan id pelanggan anda: ")
    
    #query cek dibawah ini berfungsi untuk mengecek apakah ada id pelanggan ada di dalam tbl_pelanggan
    query_cek = "SELECT * FROM tbl_pelanggan WHERE id_pelanggan = %s"
    values_cek = (id_pelanggan,)
    cursor.execute(query_cek, values_cek)
    result_cek = cursor.fetchone()
    
    #if result berfungsi untuk, jika data pelanggan ditemukan, maka akan berlanjut
    if result_cek:
        print("Selamat datang, Anda berhasil login")
        beli_barang()
        
    #else dibawah ini berfungi untuk, jika  data pelanggan tidak ditemukan, maka akan menampilkan pesan dibawah ini
    else:
        print("Maaf, Anda tidak terdaftar sebagai anggota kami")

def beli_barang():
    # Tampilkan data barang untuk dipilih
    tampil_data_barang()
    print(" ")
    
    # Input ID produk yang ingin dibeli
    beli = input("Silahkan masukkan ID produk yang ingin Anda beli: ")
    
    # Mengecek keberadaan produk berdasarkan ID
    query_cek = "SELECT nama_produk, harga, stok FROM tbl_produk WHERE id_produk = %s"
    values_cek = (beli,)
    cursor.execute(query_cek, values_cek)
    result_cek = cursor.fetchone()
    
    if result_cek:
        nama_produk, harga, stok_tersedia = result_cek
        if stok_tersedia > 0:
            jumlah_beli = int(input("Masukkan jumlah yang ingin dibeli: "))
            
            if jumlah_beli <= stok_tersedia:
                # Mengurangi stok produk
                stok_baru = stok_tersedia - jumlah_beli
                query_update = "UPDATE tbl_produk SET stok = %s WHERE id_produk = %s"
                values_update = (stok_baru, beli)
                cursor.execute(query_update, values_update)
                mydb.commit()
                
                id_transaksi = random.randint(100000, 999999)
                total_harga = harga * jumlah_beli  # Menghitung total harga
                tanggal_transaksi = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Menyimpan transaksi ke database
                query_transaksi = "INSERT INTO tbl_transaksi (id_transaksi, id_produk, jumlah, tanggal_transaksi, total_harga) VALUES (%s, %s, %s, %s, %s)"
                values_transaksi = (id_transaksi, beli, jumlah_beli, tanggal_transaksi, total_harga)
                cursor.execute(query_transaksi, values_transaksi)
                mydb.commit()
                
                print("\nProduk berhasil dibeli. Stok telah diperbarui.")
                print("\n--- Struk Pembelian ---")
                print(f"ID Produk: {beli}")
                print(f"Nama Produk: {nama_produk}")
                print(f"Jumlah Dibeli: {jumlah_beli}")
                print(f"Total Harga: Rp {total_harga}")
                print(f"Tanggal Transaksi: {tanggal_transaksi}")
                print("------------------------")
                
                # Pilih metode pembayaran
                pilihanbayar = input("Silahkan masukkan metode pembayaran Anda (Tunai/ATM): ").lower()
                if pilihanbayar == "tunai":
                    cash(total_harga)
                elif pilihanbayar == "atm":
                    atm(total_harga)
                else:
                    print("Metode pembayaran tidak valid.")
            else:
                print("Jumlah pembelian melebihi stok yang tersedia.")
        else:
            print("Stok produk habis.")
    else:
        print("Kode Produk tidak valid, silahkan coba lagi.")
    
    # Opsi untuk membeli barang lagi
    while True:
        inputan = input("Apakah Anda ingin membeli barang lagi? (ya/tidak): ").lower()
        if inputan == "ya":
            beli_barang()
        elif inputan == "tidak":
            break
        else:
            print("Input tidak valid. Silahkan masukkan 'ya' atau 'tidak'.")
    
                   
def buat_membership():
    id_pelanggan = int(input("Masukan id yang ingin anda buat: "))
    nama_pelanggan = input("Masukkan nama Anda: ")
    alamat = input("Masukkan Alamat Anda: ")
    nomor_telepon = input("Masukkan no. telepon anda: ")
    email = input("Masukkan email anda: ")
    
    query = "INSERT INTO tbl_pelanggan (id_pelanggan, nama_pelanggan, alamat, nomor_telepon, email) VALUES (%s, %s, %s, %s, %s)"
    values = (id_pelanggan, nama_pelanggan, alamat, nomor_telepon, email)
    cursor.execute(query, values)
    mydb.commit()
    print("Data berhasil ditambahkan")

while True:
    print("Selamat Datang, Anda Ingin Login Sebagai?")
    print("1. Owner")
    print("2. Admin")
    print("3. User")
    print("4. Keluar")
    try:
        #buat login
        login = input("Silahkan Masukkan Opsi: ")
        
        if login == "1":
            pwowner = "ownertoko"
            pwloginowner = input("Hai Owner Toko, Silahkan Masukkan Password anda: ")
            while True:
                try:
                    print(" ")
                    print("1. Lihat Stock")
                    print("2. Lihat Hasil Penjualan")
                    print("3. Keluar dari Sistem")
                    pilowner = input("Silahkan Masukkan Opsi Anda: ")
                    if pilowner == "1":
                        tampil_data_barang()
                    if pilowner == "2":
                        continue
                    if pilowner == "3":
                        break
                except ValueError: print("Pilihan Anda Tidak Valid")
                
        #jika dipilih 2, maka akan masuk  ke menu admin
        if login == "2":
            login_admin = input("Masukan username anda: ")
            
            #getpass.getpass berfungsi agar saat input password, jadi bulet bulet
            password = getpass.getpass("Masukkan password anda: ")
            
            #usrnm dan pwd hanya sebagai variable untuk login admin
            usrnm = "kelompok2"
            pwd = "daspro"
            
            #if dibawah ini untuk menentukan, apakah input loginadmin dan password, sama dengan variable yang diatas ini
            if login_admin == usrnm and password == pwd:
                print("Selamat datang")
                print("Anda berhasil login sebagai Admin")
                
                #while True berfungsi untuk mengulang terus  menerus, sampai user memilih keluar

                while True:
                    tampil_data_barang()
                    print(" ")
                    print("1. Tambah Stock")
                    print("2. Update Stock")
                    print("3. Hapus Stock")
                    print("4. Keluar")
                    
                    #try ini  untuk menangkap inputan user,  jika inputan user salah maka akan muncul valueerror
                    try: 
                        opsi_admin = input("Masukkan pilihan anda: ")
                        
                        #tambah_data(), untuk memanggil  fungsi tambah data
                        if opsi_admin == "1":
                            tambah_data()
                            
                        #update_stock(), untuk memanggil fungsi update stock
                        elif opsi_admin == "2":
                            update_stock()
                            
                        #hapus_stock(), untuk memanggil fungsi hapus stock    
                        elif opsi_admin == "3":
                            hapus_stock()
                            
                        #4, untuk keluar dari menu admin
                        elif opsi_admin == "4":
                            print("Keluar dari sistem")
                            break
                        else:
                            print("Pilihan tidak valid, silahkan coba lagi")
                            
                    #except valuerror untuk mengatasi pilihan diluar dari opsi tersebut       
                    except ValueError:
                        print("Input tidak valid Silakan masukkan angka yang benar.")
            
            #else dibawah ini berfungsi untuk menentukan selain dari variable diatas tadi(usrnm dan pwd) maka gagal login
            else:
                print("Login gagal, silahkan coba lagi")
        
        #elif dibawah ini jika menginputkan login sebagai user
        elif login == "3":
            while True:
                print(" ")
                print("Silahkan Pilih Opsi Dibawah Ini ")
                print("(Jika Menggunakan Membership, akan ada potongan harga)")
                print("1. Sudah Mempunyai Membership")
                print("2. Buat Akun Membership ")
                print("3. Lanjutkan Tanpa Akun Membership")
                print("4. Keluar") 
                login_user = int(input("Silahkan Masukkan Opsi Pilihan anda: "))
                if login_user == 1:
                    login_membership()
                if login_user == 2:
                    buat_membership()
                if login_user == 3:
                    beli_barang()
                    while True:
                        try:
                            inputan = input("apakah anda ingin membeli barang lagi? (ya/tidak): ")
                            if inputan == "ya":
                                beli_barang()
                            elif inputan == "tidak":
                                break
                        except ValueError:
                            print("Input tidak valid Silakan masukkan angka yang benar.")
                if login_user == 4:
                    print("Keluar dari opsi")
                    break
            pilihanbayar = input("Silahkan masukkan Metode Pilihan pembayaran anda (Tunai/Atm): ")
            if pilihanbayar == "Tunai":
                cash()
            if pilihanbayar == "Atm":
                atm()
            
        #elif dibawah ini untuk berhenti dari pengulangan
        elif login == "4":
            print("Keluar Dari Sistem")
            break
        else:
            print("Pilihan tidak valid, silahkan coba lagi")
    except ValueError:
        print("Input tidak valid Silakan masukkan angka yang benar.")
