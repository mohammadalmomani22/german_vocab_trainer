from django.urls import path
from . import views

urlpatterns = [
    path('', views.word_list, name='word_list'),
    path('vocab/', views.vocab_category_overview, name='vocab_category_overview'),
    path('vocab/<str:level>/', views.vocab_level, name='vocab_level'),
    path('vocab/<str:level>/<str:category_slug>/', views.vocab_category, name='vocab_category'),
    path('quiz/setup/', views.quiz_setup, name='quiz_setup'),
    path('quiz/start/', views.quiz_start, name='quiz_start'),
    path('quiz/question/<int:index>/', views.quiz_question, name='quiz_question'),
    path('quiz/result/', views.quiz_result, name='quiz_result'),
    path('mistakes/', views.mistakes_review, name='mistakes_review'),
    path('mistakes/clear/', views.clear_mistakes, name='clear_mistakes'),
]