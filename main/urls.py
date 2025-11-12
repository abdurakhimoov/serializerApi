from django.urls import path
from .views import author_list, author_detail, book_list, book_detail


urlpatterns = [
    path('list_author/', author_list, name='author_list'),
    path('detail_author/<int:id>/', author_detail, name='author_detail'),
    path('list_book', book_list, name='book_list'),
    path('detail_book/<int:id>/', book_detail, name='book_detail')
]