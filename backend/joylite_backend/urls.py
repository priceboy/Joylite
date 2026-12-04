from django.contrib import admin
from django.urls import path
from catalog.views import health, product_list, site_assets

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health, name="health"),
    path("api/products/", product_list, name="products"),
    path("api/site-assets/", site_assets, name="site-assets"),
]
