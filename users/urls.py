from django.urls import path
from . import views

urlpatterns = [
    path('',          views.home,          name='home'),
    path('register/', views.register_view, name='register'),
    path('login/',    views.login_view,    name='login'),
    path('logout/',   views.logout_view,   name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('chatbot/',  views.chatbot,       name='chatbot'),
    path('chatbot/page/', views.chatbot_page, name='chatbot_page'),

]