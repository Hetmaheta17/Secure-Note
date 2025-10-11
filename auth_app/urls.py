# # auth_app/urls.py

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name="home"),
#     path('signup/', views.signup_view, name="signup"),
#     path('signin/', views.signin_view, name="signin"),
#     path('logout/', views.logout_view, name="logout"),
# ]

from django.urls import path
from . import views

urlpatterns = [
    # Auth URLs
    path('', views.home, name="home"),
    path('signup/', views.signup_view, name="signup"),
    path('signin/', views.signin_view, name="signin"),
    path('logout/', views.logout_view, name="logout"),

    # Note URLs
    path('notes/', views.notes_list, name='notes_list'),
    path('notes/new/', views.note_create, name='note_create'),
    path('notes/<int:note_id>/edit/', views.note_update, name='note_update'),
    path('notes/<int:note_id>/delete/', views.note_delete, name='note_delete'),
]