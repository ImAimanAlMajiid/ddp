def celcius_ke_fahrenheit(celcius):
    return (celcius * 9/5) + 32

print(celcius_ke_fahrenheit(0))
print(celcius_ke_fahrenheit(100))

def is_genap(angka):
    return angka % 2==0

print(is_genap(4))
print(is_genap(8))

def cek_lulus(nilai):
    if nilai >= 79:
        return "lulus"
    else:
        return "yahaha ga lulus"
print(cek_lulus(90))
print(cek_lulus(40))

def bilangan_ganjil_kurang(angka):
    ganjil = [i for i in range (1, angka) if i % 2!=0]
    return ganjil

print(bilangan_ganjil_kurang(20))
    