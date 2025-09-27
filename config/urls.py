from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('moetheadmin/', admin.site.urls),
    path('', include('words.urls')),
    path('grammar/', include('grammar.urls')),
]
