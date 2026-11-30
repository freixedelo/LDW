from django.views.generic import TemplateView
from .models import Product

class ProductListView(TemplateView):
    template_name = "products/product_list.html"

    products = Product.objects.select_related("category")