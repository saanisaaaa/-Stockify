
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'kode_produk',
            'nama_produk',
            'kategori',
            'harga',
            'stok'
        ]
