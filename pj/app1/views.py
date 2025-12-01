from django.shortcuts import render
from django.db.models import Q
from .models import Product


def get_products(request):
   
    products_price_quantity = Product.objects.filter(
        Q(price__gt=50) | Q(quantity__lt=10)
    )

    products_name_price_range = Product.objects.filter(
        Q(name__icontains='phone') & Q(price__gte=100) & Q(price__lte=500)
    )

    products_not_price_less_200 = Product.objects.exclude(
        Q(price__lt=200)
    )

    context = {
        'products_price_quantity': products_price_quantity,
        'products_name_price_range': products_name_price_range,
        'products_not_price_less_200': products_not_price_less_200,
    }

    return render(request, 'products.html', context)



from django.db.models import F

def update_products(request):
   
    Product.objects.all().update(price=F('price') + 10)

   
    products_price_greater_quantity = Product.objects.filter(price__gt=F('quantity'))


    Product.objects.all().update(quantity=F('quantity') + 1)

    context = {
        'products_price_greater_quantity': products_price_greater_quantity,
    }

    return render(request, 'updated_products.html', context)