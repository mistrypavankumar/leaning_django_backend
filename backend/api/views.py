import json
from django.forms.models import model_to_dict
from django.http import JsonResponse, HttpResponse
from products.models import Product

def api_home(request, *args, **kwargs):

    print(request.GET)  # Query parameters
    print(request.POST) # Form data

    # request --> HttpRequest object  --> Django
    body = request.body  # byte string of JSON data
    print(body)
    data = {}

    try:
        data = json.loads(body) # string of JSON data converts to python dictionary
    except:
        pass

    data['params'] = dict(request.GET)
    data['headers'] = dict(request.headers)
    data['content_type'] = request.content_type

    return JsonResponse(data)


# another way of sending json response
def another_view(request, *args, **kwargs):

    model_data = Product.objects.all().order_by('?').first()  # random product
    data = {}

    if not model_data:
        data['message'] = "No products available."
        return JsonResponse(data, status=404)
    
    # data = model_to_dict(model_data)  # Convert model instance to dictionary
    data = model_to_dict(model_data, fields=['id', 'title'])  # Selective fields

    return JsonResponse(data)



# # another way of sending json response
def another_view2(request, *args, **kwargs):

    model_data = Product.objects.all().order_by('?').first()  # random product
    data = {}

    if not model_data:
        data['message'] = "No products available."
        return JsonResponse(data, status=404)
    
    # data = model_to_dict(model_data)  # Convert model instance to dictionary
    data = model_to_dict(model_data, fields=['id', 'title', 'price'])  # Selective fields
    data_json = json.dumps(data)

    return HttpResponse(data_json, headers={"content-type": "application/json"})



# Django REST Framework way of sending json response
from rest_framework.response import Response
from rest_framework.decorators import api_view
from products.serializers import ProductSerializer


@api_view(['GET', 'POST'])
def rest_framework_view(request, *args, **kwargs):
    if request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()  # Create a new Product object
            return Response(serializer.data, status=201)

    # Handle GET request
    instance = Product.objects.all().order_by('?').first()  # Random product
    if not instance:
        return Response({"message": "No products available."}, status=404)

    serializer = ProductSerializer(instance)
    return Response(serializer.data)
