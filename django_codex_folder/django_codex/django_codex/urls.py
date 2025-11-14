
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("accounts/", include("apps.accounts.urls", namespace="accounts")),
    path("core/", include("apps.core.urls", namespace='core')),
    # path("docs/", include("apps.docs.urls", namespace="docs")),
    # path("learning/", include("apps.learning.urls", namespace="learning")),
    path('compilers/', include('apps.compilers.urls', namespace="compilers")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)