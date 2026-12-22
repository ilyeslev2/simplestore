from django.http import HttpResponse
from .models import Product

def product_list(request):
    products = Product.objects.filter(is_active=True)

    product_names = [
        product.name
        for product in products
    ]

    response_content = (
        "SimpleStore - Product List\n\n"
        + "\n".join(product_names)
    )

    return HttpResponse(response_content)

