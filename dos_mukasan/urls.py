from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse
from core.sitemaps import sitemaps
from two_factor.admin import AdminSiteOTPRequired, unpatch_admin
from two_factor.urls import urlpatterns as tf_urlpatterns

if settings.DEBUG:
    # В dev-режиме отменяем monkey-patch two_factor на AdminSite.login,
    # чтобы admin использовал стандартную форму входа без OTP.
    unpatch_admin()
else:
    admin.site.__class__ = AdminSiteOTPRequired

admin.site.site_header = "Дос-Мукасан — Управление"
admin.site.site_title  = "Дос-Мукасан"


def robots_txt(request):
    lines = [
        "User-agent: *",
        "Disallow: /mukasan-panel/",
        "Allow: /",
        f"Sitemap: {request.scheme}://{request.get_host()}/sitemap.xml",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


# Не-языковые URL (sitemap, robots, 2FA)
urlpatterns = [
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
    path('robots.txt', robots_txt),
    path('i18n/', include('django.conf.urls.i18n')),
    path('', include(tf_urlpatterns)),
]

# Языковые URL: /about/ (ru), /kk/about/ (kk), /en/about/ (en)
urlpatterns += i18n_patterns(
    path('mukasan-panel/', admin.site.urls),
    path('', include('core.urls')),
    prefix_default_language=False,
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,  document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
