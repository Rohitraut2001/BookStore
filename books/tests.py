from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Category, Author, Book, Review, Order, OrderItem


class BookStoreModelsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Fiction',
            description='Fictional literature'
        )
        self.author = Author.objects.create(
            name='Test Author',
            bio='A test author',
            nationality='Test'
        )
        self.book = Book.objects.create(
            title='Test Book',
            author=self.author,
            category=self.category,
            description='A test book',
            price=29.99,
            stock_quantity=10
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, 'Fiction')
        self.assertEqual(str(self.category), 'Fiction')

    def test_author_creation(self):
        self.assertEqual(self.author.name, 'Test Author')
        self.assertEqual(self.author.nationality, 'Test')

    def test_book_creation(self):
        self.assertEqual(self.book.title, 'Test Book')
        self.assertEqual(self.book.author, self.author)
        self.assertEqual(self.book.category, self.category)
        self.assertTrue(self.book.in_stock)

    def test_book_not_in_stock(self):
        self.book.stock_quantity = 0
        self.book.save()
        self.assertFalse(self.book.in_stock)


class BookStoreAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Fiction',
            description='Fictional literature'
        )
        self.author = Author.objects.create(
            name='Test Author',
            bio='A test author',
            nationality='Test'
        )
        self.book = Book.objects.create(
            title='Test Book',
            author=self.author,
            category=self.category,
            description='A test book',
            price=29.99,
            stock_quantity=10
        )

    def test_get_books_list(self):
        """Test getting list of books"""
        url = reverse('book-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_get_book_detail(self):
        """Test getting book details"""
        url = reverse('book-detail', args=[self.book.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test Book')

    def test_create_book_unauthorized(self):
        """Test creating book without authentication"""
        url = reverse('book-list')
        data = {
            'title': 'New Book',
            'author_id': self.author.id,
            'category_id': self.category.id,
            'description': 'A new book',
            'price': '39.99',
            'stock_quantity': 5
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_book_authorized(self):
        """Test creating book with authentication"""
        self.client.force_authenticate(user=self.user)
        url = reverse('book-list')
        data = {
            'title': 'New Book',
            'author_id': self.author.id,
            'category_id': self.category.id,
            'description': 'A new book',
            'price': '39.99',
            'stock_quantity': 5
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 2)

    def test_get_categories(self):
        """Test getting categories"""
        url = reverse('category-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_authors(self):
        """Test getting authors"""
        url = reverse('author-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_book_filtering(self):
        """Test book filtering by category"""
        url = reverse('book-list')
        response = self.client.get(url, {'category': self.category.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_book_search(self):
        """Test book search functionality"""
        url = reverse('book-list')
        response = self.client.get(url, {'search': 'Test'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_featured_books(self):
        """Test featured books endpoint"""
        # Create a review to make the book featured
        Review.objects.create(
            book=self.book,
            user=self.user,
            rating=5,
            comment='Great book!'
        )
        
        url = reverse('book-featured')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

