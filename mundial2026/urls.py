from django.contrib import admin
from django.urls import path
from album import views

# 👇 IMPORTANTE para imágenes
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('team/', views.TeamListView.as_view(), name='team-list'),
    path('team/<int:pk>/', views.TeamDetailView.as_view(), name='team-detail'),
]

# 👇 ESTO HACE QUE SE VEAN LAS IMÁGENES
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)