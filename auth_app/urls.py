# # auth_app/urls.py

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name="home"),
#     path('signup/', views.signup_view, name="signup"),
#     path('signin/', views.signin_view, name="signin"),
#     path('logout/', views.logout_view, name="logout"),
# ]

# auth_app/urls.py

# auth_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # The main dashboard page is now definitively named 'notes_list'
    path('', views.home, name="notes_list"),
    
    # Auth URLs
    path('signup/', views.signup_view, name="signup"),
    path('signin/', views.signin_view, name="signin"),
    path('logout/', views.logout_view, name="logout"),

    # Note URLs
    path('notes/new/', views.note_create, name='note_create'),
    path('notes/<int:note_id>/edit/', views.note_update, name='note_update'),
    path('notes/<int:note_id>/delete/', views.note_delete, name='note_delete'),
]