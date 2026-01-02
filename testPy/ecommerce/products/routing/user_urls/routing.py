from django.urls import path
from ecommerce.products.views import product_view

urlpatterns = [
    path('products/', product_view.product_list),
    path('products/<int:id>/', product_view.product_detail),
]
