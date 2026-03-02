from abc import ABC, abstractmethod

# ============================================================
#  ABSTRACT CLASS (Abstraction + Encapsulation)
# ============================================================
class BarangElektronik(ABC):
    def __init__(self, nama, harga_dasar):
        self.nama = nama
        self.__stok = 0
        self.__harga_dasar = harga_dasar

    # --- Getter ---
    @property
    def stok(self):
        return self.__stok

    @property
    def harga_dasar(self):
        return self.__harga_dasar

    # --- Setter / Method stok (dengan validasi) ---
    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    # --- Abstract Methods (Polymorphism contract) ---
    @abstractmethod
    def tampilkan_detail(self, jumlah):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass


# ============================================================
#  CLASS ANAK: Laptop (Inheritance)
# ============================================================
class Laptop(BarangElektronik):
    PAJAK = 0.10  # 10%

    def __init__(self, nama, harga_dasar, processor):
        super().__init__(nama, harga_dasar)
        self.processor = processor

    # Polymorphism — Override tampilkan_detail
    def tampilkan_detail(self, jumlah):
        pajak = self.harga_dasar * self.PAJAK
        subtotal = self.hitung_harga_total(jumlah)
        print(f"  [LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f"  Harga Dasar: Rp {self.harga_dasar:,.0f} | Pajak(10%): Rp {pajak:,.0f}")
        print(f"  Beli: {jumlah} unit | Subtotal: Rp {subtotal:,.0f}")

    # Polymorphism — Override hitung_harga_total
    def hitung_harga_total(self, jumlah):
        harga_per_unit = self.harga_dasar * (1 + self.PAJAK)
        return harga_per_unit * jumlah


# ============================================================
#  CLASS ANAK: Smartphone (Inheritance)
# ============================================================
class Smartphone(BarangElektronik):
    PAJAK = 0.05  # 5%

    def __init__(self, nama, harga_dasar, kamera):
        super().__init__(nama, harga_dasar)
        self.kamera = kamera

    # Polymorphism — Override tampilkan_detail
    def tampilkan_detail(self, jumlah):
        pajak = self.harga_dasar * self.PAJAK
        subtotal = self.hitung_harga_total(jumlah)
        print(f"  [SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f"  Harga Dasar: Rp {self.harga_dasar:,.0f} | Pajak(5%): Rp {pajak:,.0f}")
        print(f"  Beli: {jumlah} unit | Subtotal: Rp {subtotal:,.0f}")

    # Polymorphism — Override hitung_harga_total
    def hitung_harga_total(self, jumlah):
        harga_per_unit = self.harga_dasar * (1 + self.PAJAK)
        return harga_per_unit * jumlah


# ============================================================
#  FUNGSI KERANJANG BELANJA (Polymorphism in action)
# ============================================================
def proses_transaksi(daftar_barang):
    """
    Menerima list berisi tuple (objek_barang, jumlah_beli),
    menampilkan struk dan total tagihan.
    """
    print("\n--- STRUK TRANSAKSI ---")
    total = 0
    for i, (barang, jumlah) in enumerate(daftar_barang, start=1):
        print(f"{i}.", end=" ")
        barang.tampilkan_detail(jumlah)       # Polymorphism: dipanggil sama, hasilnya beda
        total += barang.hitung_harga_total(jumlah)
    print("-" * 40)
    print(f"TOTAL TAGIHAN: Rp {total:,.0f}")


# ============================================================
#  MAIN PROGRAM — Alur User Story
# ============================================================
if __name__ == "__main__":

    # 1) Admin membuat data produk
    print("--- SETUP DATA ---")
    laptop1    = Laptop("ROG Zephyrus", 20_000_000, "Ryzen 9")
    smartphone1 = Smartphone("iPhone 13", 15_000_000, "12MP")

    # 2) Admin mengisi stok (termasuk percobaan nilai negatif)
    laptop1.tambah_stok(10)          # Berhasil
    smartphone1.tambah_stok(-5)      # Gagal — validasi menolak
    smartphone1.tambah_stok(20)      # Berhasil

    # 3) User membeli 2 Laptop dan 1 Smartphone
    keranjang = [
        (laptop1,     2),
        (smartphone1, 1),
    ]

    # 4) Tampilkan struk + total tagihan
    proses_transaksi(keranjang)