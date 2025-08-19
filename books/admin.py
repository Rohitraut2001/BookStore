from django.contrib import admin
from .models import Category, Author, Book, Review, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']
    ordering = ['name']


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'nationality', 'birth_date', 'created_at']
    search_fields = ['name', 'bio', 'nationality']
    list_filter = ['nationality', 'birth_date', 'created_at']
    ordering = ['name']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'price', 'stock_quantity', 
                   'condition', 'is_available', 'created_at']
    list_filter = ['category', 'author', 'condition', 'language', 'is_available', 
                  'publication_date', 'created_at']
    search_fields = ['title', 'description', 'isbn', 'publisher']
    list_editable = ['price', 'stock_quantity', 'is_available']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'author', 'category', 'description')
        }),
        ('Details', {
            'fields': ('isbn', 'publication_date', 'publisher', 'pages', 'language')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'stock_quantity', 'condition', 'is_available')
        }),
        ('Media', {
            'fields': ('cover_image',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['book', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['book__title', 'user__username', 'comment']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    readonly_fields = ['price']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'total_amount', 'status', 'order_date']
    list_filter = ['status', 'order_date']
    search_fields = ['user__username', 'user__email', 'shipping_address']
    ordering = ['-order_date']
    readonly_fields = ['order_date', 'updated_at']
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Order Information', {
            'fields': ('user', 'status', 'total_amount')
        }),
        ('Shipping', {
            'fields': ('shipping_address',)
        }),
        ('Timestamps', {
            'fields': ('order_date', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

