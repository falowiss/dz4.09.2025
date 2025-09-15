# from django.db.models import Count, Avg, Max, Min, Sum
# from .models import Book

# total_books = Book.objects.count()
# avg_price = Book.objects.aggregate(avg_price=Avg('price'))['avg_price']
# most_expensive = Book.objects.order_by('-price').first()
# cheapest = Book.objects.order_by('price').first()
# total_pages = Book.objects.aggregate(total_pages=Sum('pages'))['total_pages']


# from django.db.models import Count, Avg, Sum, Max, Min

# books_by_genre = Book.objects.values('genre__name').annotate(count=Count('id'))
# avg_price_by_author = Book.objects.values('author__name').annotate(avg_price=Avg('price'))
# pages_by_author = Book.objects.values('author__name').annotate(total_pages=Sum('pages'))
# years_by_author = Book.objects.values('author__name').annotate(
#     oldest=Min('publication_year'),
#     newest=Max('publication_year')
# )




from django.db.models import F, Case, When, Value, FloatField
from django.db.models.functions import Cast

expensive_books = Book.objects.annotate(
    is_expensive=Case(
        When(price__gt=1000, then=Value('Да')),
        default=Value('Нет'),
        output_field=models.CharField()
    )
)

books_with_page_cost = Book.objects.annotate(
    cost_per_page=Cast(F('price') / F('pages'), FloatField())
)

books_with_age = Book.objects.annotate(
    age_category=Case(
        When(publication_year__lt=2000, then=Value('Старая')),
        default=Value('Новая'),
        output_field=models.CharField()
    )
)
