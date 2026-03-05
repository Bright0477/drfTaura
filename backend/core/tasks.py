from celery import shared_task
from django.core.cache import cache
from .models import Book


@shared_task
def cache_book_count():
    count = Book.objects.count()
    cache.set('book_count', count, timeout=3600)
    return count
