from django.shortcuts import render

from django.http import HttpRequest, HttpResponse

from .models import Category, News

all_news = [
    {"id": 1, "title": "Texnologiya yangiliklari", "content": "Yangi AI modellari taqdim etildi.", "author": "Ali Valiyev", "category": "IT", "views": 120, "created_at": "2024-03-20"},
    {"id": 2, "title": "Sport olami", "content": "Futbol bo'yicha chempionat yakunlandi.", "author": "Sami Olimov", "category": "Sport", "views": 450, "created_at": "2024-03-21"},
    {"id": 3, "title": "Iqtisodiyot", "content": "Valyuta kursi pasayishni boshladi.", "author": "Zuhra Akromova", "category": "Moliya", "views": 890, "created_at": "2024-03-22"},
    {"id": 4, "title": "Sog'liqni saqlash", "content": "Bahorgi vitaminlar foydasi haqida.", "author": "Doktor Aziz", "category": "Salomatlik", "views": 320, "created_at": "2024-03-23"},
    {"id": 5, "title": "Kosmos sirlari", "content": "Marsda yangi kraterlar aniqlandi.", "author": "Eshmatov J.", "category": "Fan", "views": 1500, "created_at": "2024-03-24"}
]


def home(request: HttpRequest):
    news = News.objects.all()
    categories = News.objects.all()

    context = {
        'news': news,
        'categories': categories
    }
    return render(request, 'main/index.html', context)


def news_detail(request, news_id: int):
    for news in all_news:
        if news.get('id') == news_id:
            context = {
                'news': news
            }
            return render(request, 'main/detail.html', context)
    return HttpResponse('News Not Found', status=404)
