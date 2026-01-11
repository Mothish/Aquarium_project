from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Cart, CartItem
from products.models import Product
from .serializers import CartSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Cart, CartItem, Order, OrderItem
from .serializers import CartSerializer, OrderSerializer

# 1. CART VIEW
class CartAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)

    def post(self, request):
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        
        # Lazy import to avoid circular error
        from products.models import Product
        
        cart, _ = Cart.objects.get_or_create(user=request.user)
        product = get_object_or_404(Product, id=product_id)
        
        item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            item.quantity += quantity
        else:
            item.quantity = quantity
        item.save()
        return Response({'message': 'Item added to cart'})

# 2. PLACE ORDER VIEW
class PlaceOrderAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        cart = get_object_or_404(Cart, user=request.user)
        cart_items = CartItem.objects.filter(cart=cart)

        if not cart_items.exists():
            return Response({'error': 'Cart is empty'}, status=400)

        total_price = sum(item.product.price * item.quantity for item in cart_items)
        
        # Create Order
        order = Order.objects.create(user=request.user, total_price=total_price)

        for item in cart_items:
            # Create Order Item
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )
            # Reduce Stock
            product = item.product
            product.stock -= item.quantity
            product.save()
        
        # Clear Cart
        cart_items.delete()
        return Response({'message': 'Order placed successfully!'})

# 3. ORDER HISTORY VIEW (👇 This was missing!)
class OrderHistoryAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Fetch orders for the logged-in user, newest first
        orders = Order.objects.filter(user=request.user).order_by('-created_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)