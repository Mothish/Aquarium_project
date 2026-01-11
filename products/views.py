# from django.shortcuts import render, get_object_or_404
# from .models import Product

# # View to list all products
# def product_list(request):
#     products = Product.objects.all()  # Fetch all products
#     return render(request, 'products/product_list.html', {'products': products})

# # View for a single product's details
# def product_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     return render(request, 'products/product_detail.html', {'product': product})


from django.shortcuts import render, get_object_or_404
from .models import Product

# REST framework imports
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer

#for search functionality
from django.db.models import Q

# =========================
# HTML TEMPLATE VIEWS
# =========================

# def product_list(request):
#     products = Product.objects.all()
#     return render(request, 'products/product_list.html', {'products': products})


# def product_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     return render(request, 'products/product_detail.html', {'product': product})


# =========================
# API VIEWS (JSON)
# =========================

@api_view(['GET'])
def api_product_list(request):
    products = Product.objects.all()
    search_query = request.GET.get('search', None)

    #search filter query
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    serializer = ProductSerializer(products, many=True)

    #category filter logic
    category_query = request.GET.get('category', None)
    if category_query:
        # iexact means "case-insensitive exact match"
        products = products.filter(category__iexact=category_query)

    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def api_product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data)

