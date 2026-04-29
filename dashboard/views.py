from django.shortcuts import render
from django.conf import settings


def dashboard(request):
    """Главная страница аналитики."""
    context = {
        'firm_id': settings.TWOGIS_FIRM_ID,
        'firm_url': settings.TWOGIS_FIRM_URL,
        'api_configured': settings.TWOGIS_API_KEY not in ('ВАШ_КЛЮЧ_2GIS_API', ''),
    }
    return render(request, 'dashboard/index.html', context)


def settings_page(request):
    """Страница настройки API-ключа."""
    message = None
    if request.method == 'POST':
        api_key = request.POST.get('api_key', '').strip()
        if api_key:
            # В реальном проекте: сохранять в БД или .env
            # Здесь просто показываем как это сделать
            message = {
                'type': 'success',
                'text': f'Ключ получен ({api_key[:8]}...). Обновите TWOGIS_API_KEY в settings.py или .env'
            }
        else:
            message = {'type': 'error', 'text': 'Введите API-ключ'}

    context = {
        'current_key': settings.TWOGIS_API_KEY,
        'firm_id': settings.TWOGIS_FIRM_ID,
        'message': message,
    }
    return render(request, 'dashboard/settings.html', context)
