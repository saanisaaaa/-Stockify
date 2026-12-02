
from django.db import models


class Product(models.Model):
    kode_produk = models.CharField(max_length=20, unique=True)
    nama_produk = models.CharField(max_length=100)
    kategori = models.CharField(max_length=50)
    harga = models.DecimalField(max_digits=12, decimal_places=2)
    stok = models.PositiveIntegerField(default=0)
    tanggal_ditambahkan = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_produk
    