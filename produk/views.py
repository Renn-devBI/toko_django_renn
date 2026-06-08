from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Produk
from .forms import ProdukForm

@login_required
def index(request):
    # Track page visits using session
    num_visits = request.session.get('num_visits', 0) + 1
    request.session['num_visits'] = num_visits

    produk_list = Produk.objects.all().order_by('nama')
    return render(request, 'produk/index.html', {
        'produk_list': produk_list,
        'num_visits': num_visits
    })


@login_required
def tambah(request):
    if request.method == 'POST':
        form = ProdukForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produk berhasil ditambahkan!')
            return redirect('produk:index')
    else:
        form = ProdukForm()
    return render(request, 'produk/form.html', {'form': form, 'action': 'Tambah'})

@login_required
def edit(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    if request.method == 'POST':
        form = ProdukForm(request.POST, instance=produk)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produk berhasil diperbarui!')
            return redirect('produk:index')
    else:
        form = ProdukForm(instance=produk)
    return render(request, 'produk/form.html', {'form': form, 'action': 'Edit'})

@login_required
def hapus(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    if request.method == 'POST':
        produk.delete()
        messages.success(request, 'Produk berhasil dihapus!')
        return redirect('produk:index')
    return render(request, 'produk/hapus.html', {'produk': produk})
