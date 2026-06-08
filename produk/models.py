from django.db import models

class Produk(models.Model):
    nama = models.CharField(max_length=200)
    harga = models.DecimalField(max_digits=12, decimal_places=2)
    stok = models.IntegerField()

    def __str__(self):
        return self.nama

    class Meta:
        verbose_name = "Produk"
        verbose_name_plural = "Produk"
