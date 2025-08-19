from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django.db.models import Q, Avg
from .models import Category, Author, Book, Review, Order, OrderItem
from .serializers import (
    CategorySerializer, AuthorSerializer, BookSerializer, BookListSerializer,
    ReviewSerializer, OrderSerializer, OrderCreateSerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet for Category model"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class AuthorViewSet(viewsets.ModelViewSet):
    """ViewSet for Author model"""
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    search_fields = ['name', 'bio', 'nationality']
    ordering_fields = ['name', 'birth_date', 'created_at']
    ordering = ['name']
    filterset_fields = ['nationality']
    
    @action(detail=True, methods=['get'])
    def books(self, request, pk=None):
        """Get all books by a specific author"""
        author = self.get_object()
        books = author.books.all()
        serializer = BookListSerializer(books, many=True)
        return Response(serializer.data)


class BookViewSet(viewsets.ModelViewSet):
    """ViewSet for Book model"""
    queryset = Book.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    search_fields = ['title', 'description', 'isbn', 'publisher']
    ordering_fields = ['title', 'price', 'publication_date', 'created_at', 'stock_quantity']
    ordering = ['-created_at']
    filterset_fields = ['category', 'author', 'condition', 'language', 'is_available']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return BookListSerializer
        return BookSerializer
    
    def get_queryset(self):
        queryset = Book.objects.all()
        
        # Filter by price range
        min_price = self.request.query_params.get('min_price', None)
        max_price = self.request.query_params.get('max_price', None)
        
        if min_price is not None:
            queryset = queryset.filter(price__gte=min_price)
        if max_price is not None:
            queryset = queryset.filter(price__lte=max_price)
        
        # Filter by stock availability
        in_stock = self.request.query_params.get('in_stock', None)
        if in_stock is not None:
            if in_stock.lower() == 'true':
                queryset = queryset.filter(stock_quantity__gt=0)
            elif in_stock.lower() == 'false':
                queryset = queryset.filter(stock_quantity=0)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured books (books with highest ratings)"""
        featured_books = Book.objects.annotate(
            avg_rating=Avg('reviews__rating')
        ).filter(
            avg_rating__isnull=False,
            is_available=True
        ).order_by('-avg_rating')[:10]
        
        serializer = BookListSerializer(featured_books, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def new_releases(self, request):
        """Get recently published books"""
        new_books = Book.objects.filter(
            publication_date__isnull=False,
            is_available=True
        ).order_by('-publication_date')[:10]
        
        serializer = BookListSerializer(new_books, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def on_sale(self, request):
        """Get books that are on sale (you can customize this logic)"""
        on_sale_books = Book.objects.filter(
            is_available=True,
            stock_quantity__gt=0
        ).order_by('price')[:10]
        
        serializer = BookListSerializer(on_sale_books, many=True)
        return Response(serializer.data)


class ReviewViewSet(viewsets.ModelViewSet):
    """ViewSet for Review model"""
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    ordering_fields = ['rating', 'created_at']
    ordering = ['-created_at']
    filterset_fields = ['book', 'rating']
    
    def get_queryset(self):
        return Review.objects.select_related('user', 'book')
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_reviews(self, request):
        """Get reviews by the current user"""
        if not request.user.is_authenticated:
            return Response(
                {"detail": "Authentication required"}, 
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        user_reviews = Review.objects.filter(user=request.user)
        serializer = ReviewSerializer(user_reviews, many=True)
        return Response(serializer.data)


class OrderViewSet(viewsets.ModelViewSet):
    """ViewSet for Order model"""
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)
    
    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def order_history(self, request):
        """Get order history for the current user"""
        orders = Order.objects.filter(user=request.user).order_by('-order_date')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        """Update order status (admin only)"""
        order = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Order.STATUS_CHOICES):
            return Response(
                {"detail": "Invalid status"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.status = new_status
        order.save()
        serializer = OrderSerializer(order)
        return Response(serializer.data)
