from django import forms
from .models import Produk

class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ['nama', 'harga', 'stok']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Produk'}),
            'harga': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Harga'}),
            'stok': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Stok'}),
        }
        labels = {
            'nama': 'Nama Produk',
            'harga': 'Harga (Rp)',
            'stok': 'Stok',
        }
