from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Product

@require_GET
def health(request):
    return JsonResponse({"status": "ok", "service": "Joylite API"})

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
