from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):

    my_tax = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'title', 'content', 'price', 'sale_price', 'my_tax']  # include all properties

    def get_my_tax(self, obj):
        if not hasattr(obj, 'id'):
            return None
        
        if not isinstance(obj, Product):
            return None
        
        return obj.tax_rate()
