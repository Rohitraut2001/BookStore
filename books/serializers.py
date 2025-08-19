from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Author, Book, Review, Order, OrderItem


class UserSerializer(serializers.ModelSerializer):
    """User serializer for reviews and orders"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class CategorySerializer(serializers.ModelSerializer):
    """Category serializer"""
    class Meta:
        model = Category
        fields = '__all__'


class AuthorSerializer(serializers.ModelSerializer):
    """Author serializer"""
    books_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Author
        fields = '__all__'
    
    def get_books_count(self, obj):
        return obj.books.count()


class BookSerializer(serializers.ModelSerializer):
    """Book serializer with nested author and category"""
    author = AuthorSerializer(read_only=True)
    author_id = serializers.IntegerField(write_only=True)
    category = CategorySerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True)
    reviews_count = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
    
    def get_reviews_count(self, obj):
        return obj.reviews.count()
    
    def get_average_rating(self, obj):
        reviews = obj.reviews.all()
        if reviews:
            return sum(review.rating for review in reviews) / reviews.count()
        return 0
    
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value
    
    def validate_stock_quantity(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock quantity cannot be negative.")
        return value


class BookListSerializer(serializers.ModelSerializer):
    """Simplified book serializer for list views"""
    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    reviews_count = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'category', 'price', 'stock_quantity', 
                 'condition', 'cover_image', 'is_available', 'reviews_count', 
                 'average_rating', 'created_at']
    
    def get_reviews_count(self, obj):
        return obj.reviews.count()
    
    def get_average_rating(self, obj):
        reviews = obj.reviews.all()
        if reviews:
            return round(sum(review.rating for review in reviews) / reviews.count(), 1)
        return 0


class ReviewSerializer(serializers.ModelSerializer):
    """Review serializer"""
    user = UserSerializer(read_only=True)
    book_title = serializers.CharField(source='book.title', read_only=True)
    
    class Meta:
        model = Review
        fields = '__all__'
        read_only_fields = ['user', 'created_at', 'updated_at']
    
    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class OrderItemSerializer(serializers.ModelSerializer):
    """Order item serializer"""
    book = BookSerializer(read_only=True)
    book_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = OrderItem
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    """Order serializer with nested order items"""
    user = UserSerializer(read_only=True)
    order_items = OrderItemSerializer(many=True, read_only=True)
    books_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['user', 'order_date', 'updated_at']
    
    def get_books_count(self, obj):
        return obj.order_items.count()
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class OrderCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating orders"""
    order_items = OrderItemSerializer(many=True)
    
    class Meta:
        model = Order
        fields = ['shipping_address', 'order_items']
    
    def create(self, validated_data):
        order_items_data = validated_data.pop('order_items')
        order = Order.objects.create(
            user=self.context['request'].user,
            **validated_data
        )
        
        total_amount = 0
        for item_data in order_items_data:
            book = Book.objects.get(id=item_data['book_id'])
            price = book.price
            quantity = item_data['quantity']
            
            OrderItem.objects.create(
                order=order,
                book=book,
                quantity=quantity,
                price=price
            )
            
            total_amount += price * quantity
        
        order.total_amount = total_amount
        order.save()
        
        return order

