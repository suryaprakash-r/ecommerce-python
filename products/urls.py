from django.urls import path
from .views import product_list, category_products, product_search

urlpatterns = [
    path('', product_list, name="product_list"),
    path('category/<str:category>/', category_products, name='category_products'), 
    path('search/', product_search, name='product_search'),
]