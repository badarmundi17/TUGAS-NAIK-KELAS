from django.contrib import admin
from .models import Antrian

@admin.register(Antrian)
class AntrianAdmin(admin.ModelAdmin):
    list_display = ('nomor_antrian', 'nama_pelanggan', 'nama_barang', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('nama_pelanggan', 'nama_barang')
    ordering = ('nomor_antrian',)
