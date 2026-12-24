def mod_pow(a, b, m):
    return pow(a, b, m)


p = 19
q = 37
n = p * q
phi = (p - 1) * (q - 1)
e = 5
d = pow(e, -1, phi)

print("n =", n)
print("phi(n) =", phi)
print("Khoa cong khai:", (e, n))
print("Khoa bi mat:", (d, n))

plaintext = input("Nhap thong diep (a-z): ").lower()

if not plaintext.isalpha() or not plaintext.isascii():
    print("Thong diep khong hop le!")
else:
    ciphertext = []

    for ch in plaintext:
        m = ord(ch) - ord('a')
        c = mod_pow(m, e, n)
        ciphertext.append(c)

    with open("rsa-encrypt.dat", "w", encoding="utf-8") as f:
        f.write(" ".join(map(str, ciphertext)))

    print("Ban ma:", ciphertext)
    print("Da ghi vao file rsa-encrypt.dat")

