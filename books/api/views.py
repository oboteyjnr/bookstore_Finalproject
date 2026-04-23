from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response

from books.models import Book
from books.serializers import BookSerializer


@api_view(['GET'])
def getRoutes(request):
    routes = {
        'routes': '/api/',
        'books': '/api/books/',
        'book': '/api/books/<id>/',
    }
    return Response(routes)


@api_view(['GET'])
def getBooks(request):
    books = Book.objects.all_books()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def getBook(request, id):
    book = get_object_or_404(Book, id=id)
    serializer = BookSerializer(book)
    return Response(serializer.data)
