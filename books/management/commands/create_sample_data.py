from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date
from books.models import Category, Author, Book, Review, Order, OrderItem


class Command(BaseCommand):
    help = 'Creates sample data for the book store'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create categories
        categories = [
            {'name': 'Fiction', 'description': 'Fictional literature and novels'},
            {'name': 'Non-Fiction', 'description': 'Non-fictional books and reference materials'},
            {'name': 'Science', 'description': 'Scientific books and research'},
            {'name': 'History', 'description': 'Historical books and biographies'},
            {'name': 'Technology', 'description': 'Technology and computer science books'},
            {'name': 'Business', 'description': 'Business and management books'},
            {'name': 'Self-Help', 'description': 'Self-improvement and motivational books'},
            {'name': 'Children', 'description': 'Books for children and young adults'},
        ]
        
        created_categories = []
        for cat_data in categories:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            created_categories.append(category)
            if created:
                self.stdout.write(f'Created category: {category.name}')
        
        # Create authors
        authors = [
            {
                'name': 'J.K. Rowling',
                'bio': 'British author best known for the Harry Potter series',
                'nationality': 'British',
                'birth_date': date(1965, 7, 31)
            },
            {
                'name': 'George R.R. Martin',
                'bio': 'American novelist and short story writer',
                'nationality': 'American',
                'birth_date': date(1948, 9, 20)
            },
            {
                'name': 'Stephen King',
                'bio': 'American author of horror, supernatural fiction, suspense, and fantasy novels',
                'nationality': 'American',
                'birth_date': date(1947, 9, 21)
            },
            {
                'name': 'Agatha Christie',
                'bio': 'English writer known for her detective novels',
                'nationality': 'English',
                'birth_date': date(1890, 9, 15)
            },
            {
                'name': 'Isaac Asimov',
                'bio': 'American writer and professor of biochemistry',
                'nationality': 'American',
                'birth_date': date(1920, 1, 2)
            },
        ]
        
        created_authors = []
        for auth_data in authors:
            author, created = Author.objects.get_or_create(
                name=auth_data['name'],
                defaults=auth_data
            )
            created_authors.append(author)
            if created:
                self.stdout.write(f'Created author: {author.name}')
        
        # Create books
        books = [
            {
                'title': 'Harry Potter and the Philosopher\'s Stone',
                'author': created_authors[0],
                'category': created_categories[0],
                'isbn': '9780747532699',
                'description': 'The first novel in the Harry Potter series',
                'price': 29.99,
                'stock_quantity': 50,
                'condition': 'new',
                'publication_date': date(1997, 6, 26),
                'publisher': 'Bloomsbury',
                'pages': 223,
                'language': 'English'
            },
            {
                'title': 'A Game of Thrones',
                'author': created_authors[1],
                'category': created_categories[0],
                'isbn': '9780553103540',
                'description': 'The first novel in A Song of Ice and Fire series',
                'price': 34.99,
                'stock_quantity': 30,
                'condition': 'new',
                'publication_date': date(1996, 8, 1),
                'publisher': 'Bantam Books',
                'pages': 694,
                'language': 'English'
            },
            {
                'title': 'The Shining',
                'author': created_authors[2],
                'category': created_categories[0],
                'isbn': '9780385121675',
                'description': 'A horror novel by Stephen King',
                'price': 24.99,
                'stock_quantity': 25,
                'condition': 'new',
                'publication_date': date(1977, 1, 28),
                'publisher': 'Doubleday',
                'pages': 447,
                'language': 'English'
            },
            {
                'title': 'Murder on the Orient Express',
                'author': created_authors[3],
                'category': created_categories[0],
                'isbn': '9780007119318',
                'description': 'A detective novel featuring Hercule Poirot',
                'price': 19.99,
                'stock_quantity': 40,
                'condition': 'new',
                'publication_date': date(1934, 1, 1),
                'publisher': 'Collins Crime Club',
                'pages': 256,
                'language': 'English'
            },
            {
                'title': 'Foundation',
                'author': created_authors[4],
                'category': created_categories[2],
                'isbn': '9780553293357',
                'description': 'A science fiction novel about the Foundation',
                'price': 27.99,
                'stock_quantity': 35,
                'condition': 'new',
                'publication_date': date(1951, 5, 1),
                'publisher': 'Gnome Press',
                'pages': 255,
                'language': 'English'
            },
            {
                'title': 'The Art of War',
                'author': Author.objects.create(name='Sun Tzu', nationality='Chinese'),
                'category': created_categories[1],
                'isbn': '9780140439199',
                'description': 'Ancient Chinese text on military strategy',
                'price': 15.99,
                'stock_quantity': 60,
                'condition': 'new',
                'publication_date': date(500, 1, 1),
                'publisher': 'Penguin Classics',
                'pages': 160,
                'language': 'English'
            },
        ]
        
        created_books = []
        for book_data in books:
            book, created = Book.objects.get_or_create(
                title=book_data['title'],
                defaults=book_data
            )
            created_books.append(book)
            if created:
                self.stdout.write(f'Created book: {book.title}')
        
        # Create a test user
        user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@example.com',
                'first_name': 'Test',
                'last_name': 'User',
                'is_staff': False
            }
        )
        if created:
            user.set_password('testpass123')
            user.save()
            self.stdout.write(f'Created user: {user.username}')
        
        # Create some reviews
        review_data = [
            {'book': created_books[0], 'rating': 5, 'comment': 'Excellent book for all ages!'},
            {'book': created_books[1], 'rating': 4, 'comment': 'Great fantasy novel with complex characters'},
            {'book': created_books[2], 'rating': 5, 'comment': 'Classic horror that still scares today'},
            {'book': created_books[3], 'rating': 4, 'comment': 'Brilliant mystery with a surprising ending'},
        ]
        
        for review_data_item in review_data:
            review, created = Review.objects.get_or_create(
                book=review_data_item['book'],
                user=user,
                defaults={
                    'rating': review_data_item['rating'],
                    'comment': review_data_item['comment']
                }
            )
            if created:
                self.stdout.write(f'Created review for {review.book.title}')
        
        # Create a sample order
        if created_books:
            order = Order.objects.create(
                user=user,
                total_amount=created_books[0].price + created_books[1].price,
                shipping_address='123 Test Street, Test City, TC 12345'
            )
            
            OrderItem.objects.create(
                order=order,
                book=created_books[0],
                quantity=1,
                price=created_books[0].price
            )
            
            OrderItem.objects.create(
                order=order,
                book=created_books[1],
                quantity=1,
                price=created_books[1].price
            )
            
            self.stdout.write(f'Created sample order: {order.id}')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )
        self.stdout.write(f'Categories: {len(created_categories)}')
        self.stdout.write(f'Authors: {len(created_authors)}')
        self.stdout.write(f'Books: {len(created_books)}')
        self.stdout.write(f'User: {user.username} (password: testpass123)')

