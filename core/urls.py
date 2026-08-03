from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('',                            views.home,                  name='home'),
    path('about/',                      views.about,                 name='about'),
    path('about/rozhdenie/',            views.history_birth,         name='history_birth'),
    path('about/kumiry-molodezhi/',     views.history_idols,         name='history_idols'),
    path('about/predystoriya/',         views.history_prehistory,    name='history_prehistory'),
    path('about/priznanie/',            views.history_recognition,   name='history_recognition'),
    path('about/v-zenite-slavy/',       views.history_glory,         name='history_glory'),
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
]