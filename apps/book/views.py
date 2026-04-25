from rest_framework import generic, django_filters
from apps.book.serializers import BookSerializer
from apps.book.models import Book

class BookList(generics.ListCreateAPIView):
    # Ambil data dari model
    queryset = book.objects.all()
    serializer_class = BookSerializer

    # Filter data
    filter_backends = [django_filters.SearchFilter, django_filters.OrderingFilter]
    search_fields = ['title', 'author']

class BookDetail(generics.RetrieveUpdateDestroyAPIView):
    # Ambil data dari model
    queryset = book.objects.all()
    serializer_class = BookSerializer
