from django.db import connection
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Product, SiteAsset


@require_GET
def health(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except Exception:
        return JsonResponse({"status": "error", "service": "Joylite API", "database": "unavailable"}, status=503)
    return JsonResponse({"status": "ok", "service": "Joylite API", "database": "ok"})


@require_GET
def product_list(request):
    products = Product.objects.filter(is_featured=True)
    data = []
    for p in products:
        data.append({
            "id": p.pk,
            "name": p.name,
            "category": p.get_category_display(),
            "description": p.description,
            "price_xaf": p.price_xaf,
            "price_label": f"{p.price_xaf:,} XAF" if p.price_xaf is not None else "Ask for price",
            "image": p.photo_url,
            "in_stock": p.in_stock,
            "whatsapp_message": p.whatsapp_message or f"Hello Joylite, I am interested in {p.name}.",
        })
    return JsonResponse({"products": data})


@require_GET
def site_assets(request):
    assets = {}
    for asset in SiteAsset.objects.all():
        if asset.image_url:
            assets[asset.slot] = asset.image_url
    return JsonResponse({"assets": assets})
