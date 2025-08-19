from setuptools import setup, find_packages

setup(
    name="bookstore-api",
    version="1.0.0",
    description="A comprehensive REST API for a book store built with Django and Django REST Framework",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "Django>=4.2.7",
        "djangorestframework>=3.14.0",
        "django-cors-headers>=4.3.1",
        "django-filter>=23.3",
        "Pillow>=10.1.0",
        "python-decouple>=3.8",
    ],
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Framework :: Django",
        "Framework :: Django :: 4.2",
    ],
)

