from django.contrib import admin 
from django.urls import path
from django.contrib.auth import views as auth_views
from inventario import views as inv
from inventario.views import logout_view   # importamos el logout_view desde inventario

urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', logout_view, name='logout'),  # usamos la siguiente función. yth 
    # Productos
    path('', inv.producto_list, name='producto_list'),
    path('productos/nuevo/', inv.producto_create, name='producto_create'),
    path('productos/<int:pk>/editar/', inv.producto_update, name='producto_update'),
    path('productos/<int:pk>/eliminar/', inv.producto_delete, name='producto_delete'),
]