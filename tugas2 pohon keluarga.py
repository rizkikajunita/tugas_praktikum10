# ==========================================================
# PROGRAM TREE : POHON KELUARGA
# ==========================================================
# Program ini dibuat untuk mengimplementasikan struktur
# data Tree (Pohon) pada hubungan anggota keluarga.
#
# Struktur keluarga yang digunakan yaitu:
#
#               Ayah
#                 |
#                Ibu
#          /      |      \
#      Anak 1  Anak 2  Anak 3
#         |
#       Istri
#      /      \
#  Cucu 1   Cucu 2
#
# Dalam program ini:
# - Ayah dijadikan sebagai Root (akar pohon).
# - Ibu dan anak-anak menjadi Child Node.
# - Istri serta cucu-cucu menjadi node turunan.
# - Cucu 1, Cucu 2, Anak 2, dan Anak 3 merupakan
#   Leaf Node karena tidak memiliki anak lagi.
#
# Program menggunakan metode Traversal untuk
# menampilkan seluruh pohon keluarga dari atas
# ke bawah secara berurutan.
# ==========================================================


# ----------------------------------------------------------
# Membuat class Node
# ----------------------------------------------------------
# Class Node digunakan untuk merepresentasikan setiap
# anggota keluarga sebagai sebuah node.
#
# Setiap node memiliki:
# 1. nama      : menyimpan nama anggota keluarga.
# 2. children  : menyimpan daftar anak dari node tersebut.
# ----------------------------------------------------------

class Node:
    def __init__(self, nama):

        # Menyimpan nama anggota keluarga.
        self.nama = nama

        # Menyimpan daftar anak.
        self.children = []


# ----------------------------------------------------------
# Fungsi tampilkan()
# ----------------------------------------------------------
# Fungsi ini digunakan untuk menampilkan seluruh
# struktur pohon keluarga.
#
# Fungsi bekerja secara rekursif, yaitu memanggil
# dirinya sendiri sampai semua node ditampilkan.
#
# Parameter:
# node  = node yang sedang diproses.
# level = mengatur jarak tampilan agar bentuk
#         pohon terlihat rapi.
# ----------------------------------------------------------

def tampilkan(node, level=0):

    # Menampilkan nama anggota keluarga.
    print(" " * level + "- " + node.nama)

    # Menampilkan semua child yang dimiliki node.
    for child in node.children:

        # Memanggil fungsi secara rekursif.
        tampilkan(child, level + 4)


# ----------------------------------------------------------
# MEMBUAT SETIAP NODE ANGGOTA KELUARGA
# ----------------------------------------------------------

# Root (Akar)
ayah = Node("Ayah")

# Anggota keluarga lainnya
ibu = Node("Ibu")
anak1 = Node("Anak 1")
anak2 = Node("Anak 2")
anak3 = Node("Anak 3")

istri = Node("Istri Anak 1")

cucu1 = Node("Cucu 1")
cucu2 = Node("Cucu 2")


# ----------------------------------------------------------
# MENGHUBUNGKAN SETIAP NODE
# ----------------------------------------------------------
# Ayah sebagai akar memiliki Ibu sebagai anak.
# Ibu memiliki tiga orang anak.
# Anak 1 sudah menikah dan memiliki seorang istri.
# Dari pernikahan tersebut lahir Cucu 1 dan Cucu 2.
# ----------------------------------------------------------

# Ayah memiliki Ibu
ayah.children.append(ibu)

# Ibu memiliki tiga anak
ibu.children.append(anak1)
ibu.children.append(anak2)
ibu.children.append(anak3)

# Anak 1 memiliki istri
anak1.children.append(istri)

# Istri Anak 1 memiliki dua anak (cucu)
istri.children.append(cucu1)
istri.children.append(cucu2)


# ----------------------------------------------------------
# MENAMPILKAN HASIL
# ----------------------------------------------------------
# Fungsi traversal dipanggil untuk menampilkan
# seluruh struktur pohon keluarga.
# ----------------------------------------------------------

print("POHON KELUARGA")
tampilkan(ayah)
