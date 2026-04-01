from django.urls import path

from .views import home, news_detail


urlpatterns = [
    path('', home, name='home'),
    path('news/<int:news_id>/', news_detail, name='detail'),
]
