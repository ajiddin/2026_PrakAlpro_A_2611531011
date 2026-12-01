daftar_absen = input().split()
daftar_kumpul = input().split()

absen_set = set(daftar_absen)
kumpul_set = set(daftar_kumpul)

kumpul = absen_set & kumpul_set
tidak_kumpul = absen_set - kumpul 

print("submitted: ",len(kumpul), "students")
print("not submitted: ", len(tidak_kumpul), "students")

for number in daftar_absen:
    if number not in kumpul:
        print(number)