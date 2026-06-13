from Crypto.Util.number import inverse, long_to_bytes

# 1. Definisikan parameter RSA Anda di sini
# Ganti angka-angka di bawah ini dengan nilai asli dari soal
n = 140008302909569 # Modulus
e = 65537        # Public Exponent
p = 12121061        # Faktor pertama dari n (Gunakan algoritma faktorisasi jika p tidak diketahui)
c_list = [35218153185336, 20050111828502, 80089298632128, 33708677898926, 129644456456229, 14103936148096, 30003671943590] # Daftar nilai ciphertext yang dipecah (dalam bentuk integer)

# 2. Hitung q, phi, dan d
q = n // p
phi = (p - 1) * (q - 1)
d = inverse(e, phi)

# 3. Dekripsi tiap blok
decrypted_blocks = []
for c in c_list:
    m = pow(c, d, n)
    decrypted_blocks.append(m)

# 4. Ubah tiap m kembali ke bytes (big-endian) dan gabungkan flag
flag = b""
for m in decrypted_blocks:
    # long_to_bytes() secara default menggunakan format big-endian
    flag += long_to_bytes(m)

# Tampilkan hasilnya
print("Hasil Flag:", flag.decode('utf-8', errors='ignore'))
