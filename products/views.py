from django.shortcuts import render
from django.core.paginator import Paginator
from django.http import JsonResponse
from .models import Product

# Create your views here.
def product_list(request):
    products = Product.objects.all()
    
    search = request.GET.get('search')
    if search:
        products = products.filter(name__icontains=search)

    paginator = Paginator(products, 12) 
    
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    print(products.count())
    
    return render(request, 'products/product_list.html', {'page_obj': page_obj})

def category_products(request, category):
    products = Product.objects.filter(category=category)
    
    return render(request, 'products/product_list.html', {'page_obj': products})

def product_search(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(name__icontains=query)[:20]
    
    data = []
    
    for product in products:
        data.append({
            'id': product.id,
            'name': product.name,
            'description': product.description,
            'price': str(product.price),
            'image_url': product.image.url if product.image else ''
        })
    return JsonResponse(data, safe=False)