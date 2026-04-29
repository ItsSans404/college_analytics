import json
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.conf import settings
from .twogis_service import TwoGISClient


def get_client() -> TwoGISClient:
    return TwoGISClient(
        api_key=settings.TWOGIS_API_KEY,
        firm_id=settings.TWOGIS_FIRM_ID,
    )


@require_GET
def api_reviews(request):
    """GET /api/reviews/ — список отзывов."""
    limit = int(request.GET.get('limit', 50))
    offset = int(request.GET.get('offset', 0))
    sort = request.GET.get('sort', 'date_desc')
    sentiment = request.GET.get('sentiment', '')  # positive | negative | neutral | ''

    client = get_client()
    data = client.get_reviews(limit=limit + 50, offset=offset, sort=sort)

    reviews = data.get('reviews', [])
    if sentiment:
        reviews = [r for r in reviews if r.get('sentiment') == sentiment]

    # Пагинация
    total = len(reviews)
    reviews_page = reviews[offset:offset + limit]

    return JsonResponse({
        'ok': True,
        'reviews': reviews_page,
        'total': data.get('total', total),
        'offset': offset,
        'limit': limit,
        'source': data.get('source', 'unknown'),
    })


@require_GET
def api_analytics(request):
    """GET /api/analytics/ — сводная аналитика."""
    client = get_client()
    firm = client.get_firm_info()
    analytics = client.get_analytics()

    return JsonResponse({
        'ok': True,
        'firm': firm,
        'analytics': analytics,
    })


@require_GET
def api_firm_info(request):
    """GET /api/firm/ — информация об организации."""
    client = get_client()
    info = client.get_firm_info()
    return JsonResponse({'ok': True, 'firm': info})
