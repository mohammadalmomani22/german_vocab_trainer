from django.urls import path
from . import views

urlpatterns = [
    path('', views.grammar_list, name='grammar_list'),
    path('test/', views.grammar_list_minimal, name='grammar_list_minimal'),
    path('quiz/setup/', views.grammar_quiz_setup, name='grammar_quiz_setup'),
    path('quiz/start/', views.grammar_quiz_start, name='grammar_quiz_start'),
    path('quiz/question/<int:index>/', views.grammar_quiz_question, name='grammar_quiz_question'),
    path('quiz/result/', views.grammar_quiz_result, name='grammar_quiz_result'),
    path('<str:category_slug>/', views.grammar_category, name='grammar_category'),
    path('<str:category_slug>/<str:subcategory_slug>/', views.grammar_subcategory, name='grammar_subcategory'),
]
