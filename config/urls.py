"""
Routes URL principales de PronosPlatform.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

# ─── Swagger / OpenAPI ────────────────────────────────────────────────────────
schema_view = get_schema_view(
    openapi.Info(
        title="PronosPlatform API",
        default_version='v1',
        description="API REST pour la plateforme de pronostics sportifs",
        contact=openapi.Contact(email="api@pronos-platform.com"),
        license=openapi.License(name="MIT"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    # ─── Admin ────────────────────────────────────────────────────────────────
    path('admin/', admin.site.urls),

    # ─── Apps publiques ───────────────────────────────────────────────────────
    path('', include('apps.pronostics.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('bookmakers/', include('apps.bookmakers.urls')),
    path('blog/', include('apps.blog.urls')),
    path('vip/', include('apps.vip.urls')),

    # ─── API REST ─────────────────────────────────────────────────────────────
    path('api/v1/', include('apps.api.urls')),
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='api-docs'),
    path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='api-redoc'),

    # ─── CKEditor ─────────────────────────────────────────────────────────────
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

# Fichiers media en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Personnalisation admin
admin.site.site_header = "⚽ PronosPlatform Admin"
admin.site.site_title = "PronosPlatform"
admin.site.index_title = "Tableau de bord administrateur"
