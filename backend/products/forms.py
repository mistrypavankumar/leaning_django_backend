# without serializers, forms.py might look like this:

# from django import forms
# from .models import Product

# class ProductForm(forms.ModelForm):
#     class Meta:
#         model = Product
#         fields = ['title', 'content', 'price']  # specify fields to include



# with serializers, forms.py can be empty or omitted entirely
# This file can be left empty when using serializers for data validation and representation.
# backend/products/serializers.py handles the serialization and validation logic.