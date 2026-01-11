from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem

# Register Cart (Optional, but good for debugging)
admin.site.register(Cart)
admin.site.register(CartItem)

# Register Order (This is what you are looking for)
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'total_price', 'created_at']
    inlines = [OrderItemInline] # Show items inside the order

admin.site.register(Order, OrderAdmin)