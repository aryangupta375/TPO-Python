from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('menu/', views.menu_list, name='menu_list'),
    path('menu/add/', views.add_item, name='add_item'),
    path('menu/edit/<int:id>/', views.edit_item, name='edit_item'),
    path('menu/delete/<int:id>/', views.delete_item, name='delete_item'),
    path('orders/', views.order_list, name='order_list'),
    path('orders/add/', views.add_order, name='add_order'),
    path('orders/<int:id>/', views.order_detail, name='order_detail'),
    path('orders/<int:id>/update/', views.update_order, name='update_order'),
]