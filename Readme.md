Berikut versi **README.md formal (gaya laporan praktikum / akademik)** yang bisa langsung kamu gunakan di VS Code.

---

# LAPORAN ANALISIS PROGRAM

## Implementasi Konsep Object Oriented Programming (OOP) dalam Simulasi Game Sederhana

---

## 1. Pendahuluan

Program ini merupakan simulasi sistem pertarungan sederhana berbasis **Object Oriented Programming (OOP)** menggunakan bahasa Python.

Tujuan utama dari program ini adalah untuk memahami dan mengimplementasikan konsep-konsep utama OOP, yaitu:

* Abstraction
* Encapsulation
* Inheritance
* Polymorphism
* Interface / Abstract Class

Melalui studi kasus game sederhana, program ini menunjukkan bagaimana desain berbasis objek dapat menciptakan sistem yang terstruktur, fleksibel, dan mudah dikembangkan.

---

## 2. Deskripsi Umum Program

Program terdiri dari beberapa class utama:

* `GameUnit` (Abstract Class)
* `Hero`
* `Mage`
* `Archer`
* `Fighter`
* `Monster`

Setiap class memiliki peran tertentu dalam sistem pertarungan dan saling berinteraksi melalui method seperti `serang()`, `diserang()`, dan `info()`.

---

# 3. Analisis Tugas

---

## Tugas Analisis 1

### Perubahan Atribut Secara Langsung

### Percobaan

Mengubah atribut setelah instansiasi:

```python
hero1 = Hero("Layla", 100, 15)
hero1.hp = 500
print(hero1.hp)
```

### Hasil

Program tidak mengalami error dan menampilkan nilai 500.

### Analisis

Atribut HP pada class `Hero` disimpan sebagai atribut private:

```python
self.__hp
```

Penggunaan tanda `__` menyebabkan Python menerapkan konsep **encapsulation** melalui mekanisme *name mangling*.

Saat dilakukan `hero1.hp = 500`, Python tidak mengubah `__hp`, melainkan membuat atribut baru bernama `hp`.

Dengan demikian:

* `__hp` tetap menyimpan nilai asli
* `hp` menjadi atribut tambahan yang tidak digunakan sistem

### Kesimpulan

Perubahan atribut secara langsung dapat menyebabkan inkonsistensi data. Oleh karena itu, penggunaan getter dan setter sangat penting untuk menjaga integritas data.

---

## Tugas Analisis 2

### Parameter Objek pada Method `serang`

Method:

```python
def serang(self, lawan):
    lawan.diserang(self.attack_power)
```

Parameter `lawan` menerima objek, bukan string.

### Analisis

Jika parameter berupa string, maka method `diserang()` tidak dapat dipanggil karena string tidak memiliki method tersebut.

Contoh kesalahan:

```
AttributeError: 'str' object has no attribute 'diserang'
```

### Kesimpulan

Pengiriman objek sebagai parameter memungkinkan:

* Akses terhadap method dan atribut
* Interaksi antar objek
* Implementasi Polymorphism

Hal ini mencerminkan prinsip utama OOP, yaitu komunikasi antar objek.

---

## Tugas Analisis 3

### Eksperimen Fungsi `super()`

Jika baris berikut dihapus pada class `Mage`:

```python
super().__init__(name, hp, attack_power)
```

### Error yang Muncul

```
AttributeError: 'Mage' object has no attribute 'name'
```

### Analisis

Atribut `name`, `__hp`, dan `attack_power` didefinisikan dalam constructor class `Hero`.

Tanpa pemanggilan `super()`, constructor parent tidak dijalankan sehingga atribut tersebut tidak pernah dibuat.

### Peran `super()`

* Memanggil constructor parent
* Menghubungkan data child dengan parent
* Menghindari duplikasi kode
* Menjamin pewarisan berjalan dengan benar

### Kesimpulan

Fungsi `super()` sangat penting dalam mekanisme inheritance untuk memastikan struktur data class tetap lengkap.

---

## Tugas Analisis 4

### 1. Percobaan Akses Private (Name Mangling)

Percobaan:

```python
print(hero1._Hero__hp)
```

### Hasil

Nilai tetap dapat ditampilkan.

### Analisis

Python menggunakan mekanisme *name mangling*, bukan private mutlak.

Atribut `__hp` diubah menjadi:

```
_Hero__hp
```

Hal ini bertujuan untuk:

* Menghindari konflik nama
* Membatasi akses tidak sengaja

Namun secara teknis tetap dapat diakses.

### Kesimpulan

Walaupun memungkinkan, akses langsung ke atribut private melanggar prinsip encapsulation dan tidak direkomendasikan dalam praktik pemrograman yang baik.

---

### 2. Penghapusan Validasi pada Setter

Jika setter diubah menjadi:

```python
self.__hp = nilai_baru
```

Kemudian dijalankan:

```python
hero1.set_hp(-100)
```

### Hasil

HP menjadi -100.

### Analisis

Tanpa validasi, sistem tidak dapat mencegah nilai yang tidak logis dalam konteks game.

### Kesimpulan

Setter berperan penting dalam menjaga integritas dan konsistensi data.

---

## Tugas Analisis 5

### 1. Menghapus Method `serang()` pada Hero

Error yang muncul:

```
TypeError: Can't instantiate abstract class Hero with abstract method serang
```

### Analisis

Class `Hero` mewarisi `GameUnit` yang memiliki method abstract `serang()`.

Jika method tersebut tidak diimplementasikan, maka class dianggap belum memenuhi kontrak interface.

### Kesimpulan

Abstract Class memastikan semua turunan memiliki struktur yang konsisten.

---

### 2. Menginstansiasi `GameUnit`

Jika dijalankan:

```python
unit = GameUnit()
```

Akan terjadi error.

### Analisis

`GameUnit` merupakan Abstract Class yang berfungsi sebagai blueprint.

Abstract Class:

* Tidak dapat dibuat objek langsung
* Berfungsi sebagai standar desain

### Kesimpulan

Abstract Class menjaga konsistensi dan struktur sistem secara keseluruhan.

---

## Tugas Analisis 6

### 1. Penambahan Class Baru (Healer)

Class baru dapat ditambahkan tanpa mengubah struktur looping:

```python
for pahlawan in pasukan:
    pahlawan.serang(target_monster)
```

Program tetap berjalan dengan baik.

### Analisis

Hal ini menunjukkan implementasi Polymorphism yang efektif.

### Kesimpulan

Polymorphism memberikan:

* Skalabilitas tinggi
* Fleksibilitas pengembangan
* Kemudahan penambahan fitur baru

---

### 2. Perubahan Nama Method pada Child Class

Jika method `serang()` diganti menjadi `tembak_panah()`, maka override tidak terjadi.

Loop tetap memanggil `serang()`, sehingga:

* Method parent digunakan
* Atau terjadi error jika parent tidak memiliki method tersebut

### Kesimpulan

Dalam Polymorphism, nama method harus konsisten agar mekanisme override berjalan dengan benar.

---

# 4. Kesimpulan Umum

Berdasarkan seluruh analisis, dapat disimpulkan bahwa program ini berhasil mengimplementasikan konsep utama OOP secara terstruktur, yaitu:

1. **Abstraction** melalui Abstract Class `GameUnit`
2. **Encapsulation** melalui atribut private dan setter
3. **Inheritance** melalui pewarisan class
4. **Polymorphism** melalui override method
5. **Data Integrity** melalui validasi setter

Pendekatan berbasis objek memungkinkan sistem yang lebih modular, terorganisir, dan mudah dikembangkan untuk skala yang lebih besar.

---

# 5. Tujuan Pembelajaran

Melalui praktik ini, mahasiswa/pembelajar diharapkan mampu:

* Memahami konsep OOP secara konseptual dan praktis
* Mengimplementasikan Abstract Class dan inheritance
* Menerapkan prinsip encapsulation dengan benar
* Menggunakan polymorphism untuk meningkatkan skalabilitas sistem
* Mendesain struktur program yang lebih profesional

