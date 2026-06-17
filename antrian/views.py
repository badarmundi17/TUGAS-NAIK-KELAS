from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Max
from django.contrib import messages
from .models import Antrian

def dashboard(request):
    if request.method == 'POST':
        nama_pelanggan = request.POST.get('nama_pelanggan', '').strip()
        nama_barang = request.POST.get('nama_barang', '').strip()
        keterangan = request.POST.get('keterangan', '').strip()

        if nama_pelanggan and nama_barang:
            # Dapatkan nomor antrian berikutnya
            max_nomor = Antrian.objects.aggregate(Max('nomor_antrian'))['nomor_antrian__max']
            nomor_baru = (max_nomor or 0) + 1

            Antrian.objects.create(
                nomor_antrian=nomor_baru,
                nama_pelanggan=nama_pelanggan,
                nama_barang=nama_barang,
                keterangan=keterangan,
                status='menunggu'
            )
            messages.success(request, f"Antrian A-{nomor_baru} berhasil ditambahkan!")
        else:
            messages.error(request, "Nama Pelanggan dan Nama Barang wajib diisi!")
        return redirect('dashboard')

    # Dapatkan antrian berdasarkan status
    antrian_menunggu = Antrian.objects.filter(status='menunggu').order_by('nomor_antrian')
    antrian_diproses = Antrian.objects.filter(status='diproses').order_by('nomor_antrian')
    antrian_selesai = Antrian.objects.filter(status='selesai').order_by('-updated_at')[:5]  # Tampilkan 5 terakhir selesai

    # Antrian aktif yang sedang dipanggil
    sedang_dipanggil = antrian_diproses.first()

    # Total status untuk widget dashboard
    total_antrian = Antrian.objects.count()
    total_menunggu = antrian_menunggu.count()
    total_selesai = antrian_selesai.count()

    context = {
        'antrian_menunggu': antrian_menunggu,
        'antrian_diproses': antrian_diproses,
        'antrian_selesai': antrian_selesai,
        'sedang_dipanggil': sedang_dipanggil,
        'total_antrian': total_antrian,
        'total_menunggu': total_menunggu,
        'total_selesai': total_selesai,
    }
    return render(request, 'antrian/dashboard.html', context)

def proses_antrian(request, pk):
    # Ubah status antrian terpilih menjadi 'diproses'
    antrian = get_object_or_404(Antrian, pk=pk)
    
    # Otomatis ubah antrian lain yang sedang 'diproses' menjadi 'selesai' agar hanya ada 1 antrian diproses aktif
    Antrian.objects.filter(status='diproses').update(status='selesai')
    
    antrian.status = 'diproses'
    antrian.save()
    messages.info(request, f"Antrian A-{antrian.nomor_antrian} sedang dipanggil & diproses!")
    return redirect('dashboard')

def selesai_antrian(request, pk):
    antrian = get_object_or_404(Antrian, pk=pk)
    antrian.status = 'selesai'
    antrian.save()
    messages.success(request, f"Antrian A-{antrian.nomor_antrian} telah selesai dilayani!")
    return redirect('dashboard')

def hapus_antrian(request, pk):
    antrian = get_object_or_404(Antrian, pk=pk)
    nomor = antrian.nomor_antrian
    antrian.delete()
    messages.warning(request, f"Antrian A-{nomor} telah dihapus!")
    return redirect('dashboard')

def reset_antrian(request):
    Antrian.objects.all().delete()
    messages.success(request, "Semua antrian telah di-reset kembali ke awal!")
    return redirect('dashboard')
