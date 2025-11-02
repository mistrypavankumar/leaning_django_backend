from rest_framework import generics
from .models import Product
from products.serializers import ProductSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.shortcuts import get_object_or_404


# Django REST Framework Generic Views for Product model
class ProductDetailsAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # lookup_field = 'pk'  # default is 'pk', pk type is integer
product_detail_view = ProductDetailsAPIView.as_view()



# Django REST Framework Generic Views for creating Product model
class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def perform_create(self, serializer):
        # You can add custom logic here before saving the instance
        print(serializer.validated_data)

        title = serializer.validated_data.get('title')
        content = serializer.validated_data.get('content') or None

        if content is None:
            content = title

        serializer.save(content=content)

product_list_create_view = ProductListCreateAPIView.as_view()


# class ProductListAPIView(generics.ListAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer


@api_view(['GET', "POST"])
def product_alt_view(request, pk=None, *args, **kwargs):
    method = request.method  # GET, POST, PUT, DELETE, PATCH

    if method == "GET":
        # url_args??
        # get request -> details view
        if pk is not None:
            # detail view
            obj = get_object_or_404(Product, pk=pk)  # 404 if not found
            serializer = ProductSerializer(obj)
            return Response(serializer.data)

        # list view
        qs = Product.objects.all()
        serializer = ProductSerializer(qs, many=True)
        return Response(serializer.data)

    if method == "POST":
        # create view
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid(raise_exception=True):
            title = serializer.validated_data.get('title')
            content = serializer.validated_data.get('content') or None

            if content is None:
                content = title

            serializer.save(content=content)
            return Response(serializer.data)

        return Response({"error": "Not valid"}, status=405)