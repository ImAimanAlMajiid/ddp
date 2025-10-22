my_list = ["mobil","kendaraan roda empat",250,"ungu", 4]
my_list.append([15000000000000, "roda pat"])
my_list.insert(2,"bmw")

print(my_list)

pilihan = int(input("masukan pilihan"))
match pilihan:

    case 1:
        sisi = int(input("masukan sisi persegi"))
        luas_persegi = sisi * sisi
        print("luas persegi : ", luas_persegi)
    case 2: 
        radius = int(input("masukan jari jari: " ))
        luas_lingkaran = 3.14 * radius * radius
        print("luas lingkaran : ",luas_lingkaran)
    case 3: 
        alas = float(input("masukan alas segitiga " ))
        tinggi = float(input("masukan tingggi segitiga" ))

        luas_segitiga = 0,5 * alas * tinggi
        print("luas segitiga ", luas_segitiga )
    case _ :
        print("salah pilih")
