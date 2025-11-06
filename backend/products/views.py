from rest_framework import authentication, generics, mixins, permissions
from .models import Product
from products.serializers import ProductSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.shortcuts import get_object_or_404

from .permissions import IsStaffEditorPermission


# Django REST Framework Generic Views for Product model
class ProductDetailsAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # lookup_field = 'pk'  # default is 'pk', pk type is integer
product_detail_view = ProductDetailsAPIView.as_view()


class ProductUpdateAPIView(generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    lookup_field = 'pk'  # default is 'pk', pk type is integer

    def perform_update(self, serializer):

        instance = serializer.save()

        if not instance.content:
            instance.content = instance.title

            ## 

product_update_view = ProductUpdateAPIView.as_view()


class ProductDeleteAPIView(generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    lookup_field = 'pk'  # default is 'pk', pk type is integer

    def perform_destroy(self, instance):
        # custom delete logic
        super().perform_destroy(instance)


product_delete_view = ProductDeleteAPIView.as_view()


# Django REST Framework Generic Views for creating Product model
class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    authentication_classes = [authentication.SessionAuthentication]  # default is BasicAuthentication
    permission_classes = [permissions.IsAdminUser, IsStaffEditorPermission]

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



# Generic function-based view
class ProductMixInView(
    mixins.CreateModelMixin,  # for create view
    mixins.ListModelMixin,  # for list view
    mixins.RetrieveModelMixin,  # for detail view
    generics.GenericAPIView):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'  # default is 'pk', pk type is integer


    # HTTP -> GET
    def get(self, request, *args, **kwargs):
        print(args, kwargs)
        pk = kwargs.get("pk")

        if pk is not None:
            return self.retrieve(request, *args, **kwargs)

        return self.list(request, *args, **kwargs)
    
    # HTTP -> POST
    def post(self, request, *args, **kwargs):

        title = request.data.get('title')
        content = request.data.get('content') or None

        if content is None:
            content = title

        return self.create(request, *args, **kwargs)



product_minxin_view = ProductMixInView.as_view()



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