from django.db import models

class Antrian(models.Model):
    STATUS_CHOICES = [
        ('menunggu', 'Menunggu'),
        ('diproses', 'Diproses'),
        ('selesai', 'Selesai'),
        ('dibatalkan', 'Dibatalkan'),
    ]

    nomor_antrian = models.IntegerField()
    nama_pelanggan = models.CharField(max_length=100, verbose_name="Nama Pelanggan")
    nama_barang = models.CharField(max_length=100, verbose_name="Nama Barang")
    keterangan = models.TextField(blank=True, null=True, verbose_name="Keterangan")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='menunggu')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nomor_antrian']
        verbose_name = "Antrian Barang"
        verbose_name_plural = "Daftar Antrian Barang"

    def __str__(self):
        return f"A-{self.nomor_antrian} | {self.nama_pelanggan} - {self.nama_barang}"
