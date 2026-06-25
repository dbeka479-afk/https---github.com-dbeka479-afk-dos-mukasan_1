from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from django.conf.urls.i18n import i18n_patterns
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse
from core.sitemaps import sitemaps
from two_factor.admin import AdminSiteOTPRequired, unpatch_admin
from two_factor.urls import urlpatterns as tf_urlpatterns

unpatch_admin()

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

urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
