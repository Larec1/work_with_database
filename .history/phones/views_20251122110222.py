from django.shortcuts import render, get_object_or_404
from .models import Phone


def show_catalog(request):
    template = 'catalog.html'
    
    # Получаем параметр сортировки из GET-запроса
    sort = request.GET.get('sort', '')
    
    # Получаем все телефоны
    phones = Phone.objects.all()
    
    # Применяем сортировку в зависимости от параметра
    if sort == 'name':
        phones = phones.order_by('name')
    elif sort == 'min_price':
        phones = phones.order_by('price')
    elif sort == 'max_price':
        phones = phones.order_by('-price')
    # Если sort пустой или неизвестный - оставляем порядок по умолчанию
    
    context = {
        'phones': phones
    }
    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'
    # Получаем телефон по slug или возвращаем 404
    phone = get_object_or_404(Phone, slug=slug)
    
    context = {
        'phone': phone
    }
    return render(request, template, context)