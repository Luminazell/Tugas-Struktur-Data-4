# Tugas-Struktur-Data-4
# 🔗 Big Integer Linked List (Python)

**Author: Muhammad Dava D.**

---

## 📌 Deskripsi

Project ini merupakan implementasi **Big Integer Abstract Data Type (ADT)** menggunakan **Linked List** di Python.

Berbeda dari implementasi biasa yang menggunakan tipe `int` bawaan Python, project ini:

* Menyimpan angka sebagai **linked list per digit**
* Mengelola operasi secara manual
* Tidak bergantung pada integer built-in Python

---

## 🚀 Fitur

* Representasi angka besar tanpa batas
* Operasi berbasis linked list:

  * Penjumlahan (`+=`)
  * Perkalian (`*=`)
  * Left Shift (`<<=`)
* Struktur modular & mudah dikembangkan

---

## 🧠 Konsep yang Digunakan

* Linked List
* Operator Overloading
* Digit-by-digit arithmetic
* Reverse traversal technique

---

## 🛠️ Cara Menjalankan

```bash
python main.py
```

Atau langsung di script:

```python
a = BigInteger("999999999999999999")
b = BigInteger("1")

a += b
print(a)
```

---

## ⚠️ Catatan

Beberapa operasi sengaja tidak diimplementasikan:

* Pengurangan
* Pembagian
* Bitwise lengkap

Tujuannya:
👉 Memberikan ruang eksplorasi & latihan

---

## 💡 Keunikan Project

* Tidak menggunakan `int` Python sama sekali
* Full manual computation
* Cocok untuk:

  * Tugas Struktur Data
  * Latihan ADT
  * Interview prep advanced

---

## 📌 Pengembangan Selanjutnya

* Tambah operasi minus
* Implementasi division (long division)
* Optimasi ke doubly linked list
* Tambah support negatif

---

## 👤 Author

**Muhammad Dava D.**
