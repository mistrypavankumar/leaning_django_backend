import requests

endpoint = 'https://httpbin.org/status/200/'
endpoint2 = 'https://httpbin.org/anything/'
backend_endpoint = 'http://localhost:8000/api/'


def test_basic_get_request():
    # response = requests.get(backend_endpoint, params={"abc": 123}, headers={"x-abc": "true"}, json={"query": "hello world"})
    # response = requests.get(backend_endpoint, params={"abc": 123})
    response = requests.get(backend_endpoint)
    print(f"GET {backend_endpoint} - Status Code: {response.status_code}")
    # print(response.json()['message'])
    print(response.json())

# test_basic_get_request()


def test_another_view():
    another_view_endpoint = 'http://localhost:8000/api/another-view-2/'
    response = requests.get(another_view_endpoint)
    # print(response.headers)
    print(response.json())


# test_another_view()

def test_rest_framework_view():
    rest_framework_view_endpoint = 'http://localhost:8000/api/rest-framework-view/'
    response = requests.post(rest_framework_view_endpoint, json={"title": "New Product", "price": "99.99"})
    print(response.json())

# test_rest_framework_view()

def test_product_api():
    product_list_endpoint = 'http://localhost:8000/api/products/'
    # Create a new product
    new_product_data = {
        "title": "Test Product",
        "content": "This is a test product.",
        "price": "49.99"
    }
    create_response = requests.post(product_list_endpoint, json=new_product_data)
    print(f"POST {product_list_endpoint} - Status Code: {create_response.status_code}")
    created_product = create_response.json()
    print("Created Product:", created_product)

    # Retrieve the created product details
    product_id = created_product.get('id')
    if product_id:
        product_detail_endpoint = f'http://localhost:8000/api/products/{product_id}/'
        detail_response = requests.get(product_detail_endpoint)
        print(f"GET {product_detail_endpoint} - Status Code: {detail_response.status_code}")
        print("Product Details:", detail_response.json())


test_product_api()