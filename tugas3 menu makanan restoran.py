# ==========================================================
# PROGRAM TREE : MENU MAKANAN RESTORAN
# ==========================================================
# Program ini dibuat untuk mengimplementasikan struktur data
# Tree pada menu makanan di sebuah restoran.
#
# Dalam program ini:
# - Menu Restoran menjadi Root.
# - Kategori makanan menjadi Child Node.
# - Daftar makanan menjadi Leaf Node.
#
# Program menggunakan traversal untuk menampilkan
# seluruh menu yang tersedia.
# ==========================================================


# ----------------------------------------------------------
# Membuat class Node
# ----------------------------------------------------------
# Class ini digunakan untuk membuat setiap kategori
# maupun item makanan dalam bentuk node.
#
# Setiap node memiliki:
# 1. nama -> menyimpan nama menu.
# 2. children -> menyimpan daftar submenu.
# ----------------------------------------------------------

class Node:
    def __init__(self, nama):

        # Menyimpan nama menu.
        self.nama = nama

        # List kosong untuk menyimpan submenu.
        self.children = []


# ----------------------------------------------------------
# Fungsi tampilkan()
# ----------------------------------------------------------
# Fungsi ini digunakan untuk menampilkan seluruh menu
# restoran secara rekursif.
#
# Parameter:
# node  : node yang sedang diproses.
# level : mengatur jarak tampilan agar menyerupai pohon.
# ----------------------------------------------------------

def tampilkan(node, level=0):

    # Menampilkan nama menu.
    print(" " * level + "- " + node.nama)

    # Mengunjungi semua child dari node.
    for child in node.children:

        # Memanggil fungsi kembali secara rekursif.
        tampilkan(child, level + 4)


# ----------------------------------------------------------
# MEMBUAT STRUKTUR MENU RESTORAN
# ----------------------------------------------------------

# Root
menu = Node("Menu Restoran")

# Kategori utama
pembuka = Node("Makanan Pembuka")
utama = Node("Makanan Utama")
penutup = Node("Makanan Penutup")

# Isi kategori pembuka
salad = Node("Salad")
sup = Node("Sup Ayam")

# Isi kategori utama
nasigoreng = Node("Nasi Goreng")
miegoreng = Node("Mie Goreng")

# Isi kategori penutup
eskrim = Node("Es Krim")
puding = Node("Puding")


# ----------------------------------------------------------
# MENGHUBUNGKAN SETIAP NODE
# ----------------------------------------------------------
# Menu Restoran memiliki tiga kategori utama.
# Setiap kategori memiliki beberapa jenis makanan.
# ----------------------------------------------------------

menu.children.append(pembuka)
menu.children.append(utama)
menu.children.append(penutup)

pembuka.children.append(salad)
pembuka.children.append(sup)

utama.children.append(nasigoreng)
utama.children.append(miegoreng)

penutup.children.append(eskrim)
penutup.children.append(puding)


# ----------------------------------------------------------
# MENAMPILKAN HASIL
# ----------------------------------------------------------
# Fungsi traversal dipanggil untuk menampilkan
# seluruh menu restoran.
# ----------------------------------------------------------

print("MENU MAKANAN RESTORAN")
tampilkan(menu)
