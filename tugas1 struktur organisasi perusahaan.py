# ==========================================================
# PROGRAM TREE : STRUKTUR ORGANISASI PERUSAHAAN
# ==========================================================
# Program ini dibuat untuk mengimplementasikan struktur data
# Tree (Pohon) pada sebuah organisasi perusahaan.
#
# Dalam program ini:
# - CEO berperan sebagai Root (akar pohon).
# - Manager berperan sebagai Child Node (anak dari root).
# - Staf berperan sebagai Leaf Node (simpul daun) karena
#   tidak memiliki anak lagi.
#
# Program juga menggunakan metode Traversal untuk
# menampilkan seluruh isi tree dari atas ke bawah.
# ==========================================================


# ----------------------------------------------------------
# Membuat class Node
# ----------------------------------------------------------
# Class Node digunakan untuk membuat setiap simpul (node)
# pada tree. Setiap node memiliki:
# 1. nama    -> untuk menyimpan data atau nama jabatan.
# 2. children -> list yang berisi node-node anak.
# ----------------------------------------------------------

class Node:
    def __init__(self, nama):

        # Menyimpan nama jabatan atau data node.
        self.nama = nama

        # Menyimpan daftar anak dari node tersebut.
        # Awalnya kosong karena node baru belum memiliki child.
        self.children = []


# ----------------------------------------------------------
# Fungsi tampilkan()
# ----------------------------------------------------------
# Fungsi ini digunakan untuk menampilkan seluruh isi tree.
# Fungsi bekerja secara rekursif, yaitu memanggil dirinya
# sendiri untuk menampilkan setiap child node.
#
# Parameter:
# node  = node yang sedang ditampilkan.
# level = untuk mengatur jarak atau indentasi sehingga
#         bentuk tree terlihat rapi.
# ----------------------------------------------------------

def tampilkan(node, level=0):

    # Menampilkan nama node sesuai level kedalaman.
    print(" " * level + "- " + node.nama)

    # Melakukan perulangan pada semua child yang dimiliki.
    for child in node.children:

        # Memanggil fungsi tampilkan() kembali
        # untuk menampilkan node anak.
        tampilkan(child, level + 4)


# ----------------------------------------------------------
# MEMBUAT STRUKTUR ORGANISASI
# ----------------------------------------------------------
# Pada bagian ini dibuat objek-objek node yang akan
# membentuk struktur organisasi perusahaan.
# ----------------------------------------------------------

# Membuat node utama (Root)
ceo = Node("CEO")

# Membuat node manager
manager_keuangan = Node("Manager Keuangan")
manager_operasional = Node("Manager Operasional")

# Membuat node staf
staf1 = Node("Staf Akuntansi")
staf2 = Node("Staf Pajak")
staf3 = Node("Staf Gudang")
staf4 = Node("Staf Produksi")


# ----------------------------------------------------------
# MENGHUBUNGKAN NODE
# ----------------------------------------------------------
# Pada bagian ini setiap node dihubungkan sesuai
# struktur organisasi perusahaan.
#
# CEO memiliki dua manager.
# Manager Keuangan memiliki dua staf.
# Manager Operasional juga memiliki dua staf.
# ----------------------------------------------------------

# Menambahkan Manager sebagai anak dari CEO.
ceo.children.append(manager_keuangan)
ceo.children.append(manager_operasional)

# Menambahkan staf pada Manager Keuangan.
manager_keuangan.children.append(staf1)
manager_keuangan.children.append(staf2)

# Menambahkan staf pada Manager Operasional.
manager_operasional.children.append(staf3)
manager_operasional.children.append(staf4)


# ----------------------------------------------------------
# MENAMPILKAN HASIL
# ----------------------------------------------------------
# Program akan memanggil fungsi traversal untuk
# menampilkan seluruh struktur organisasi mulai
# dari CEO hingga seluruh staf yang berada di bawahnya.
# ----------------------------------------------------------

print("STRUKTUR ORGANISASI PERUSAHAAN")
tampilkan(ceo)
