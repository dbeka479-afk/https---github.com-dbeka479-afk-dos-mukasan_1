from django.urls import path, re_path
from . import views

app_name = 'core'

urlpatterns = [
    path('',                            views.home,                  name='home'),
    path('about/',                      views.about,                 name='about'),
    path('about/rozhdenie/',            views.history_birth,         name='history_birth'),
    path('members/',                    views.members,               name='members'),
    path('members/<int:pk>/',           views.member_detail,         name='member_detail'),
    path('gallery/',                    views.gallery,               name='gallery'),
    path('music/',                      views.music,                 name='music'),
    path('music/album/<int:pk>/',       views.album_detail,          name='album_detail'),
    path('archive/',                    views.archive,               name='archive'),
    path('archive/<int:pk>/',           views.archive_detail,        name='archive_detail'),
    path('dosym/',                      views.dosym,                 name='dosym'),
    path('contact/',                    views.contact,               name='contact'),
    path('api/archive-autocomplete/',   views.archive_autocomplete,  name='archive_autocomplete'),
    path('news/',                        views.news_list,             name='news_list'),
    re_path(r'^news/(?P<slug>[\w-]+)/$', views.news_detail,           name='news_detail'),
]