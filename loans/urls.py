from django.urls import path
from . import views

app_name = 'loans'

urlpatterns = [
    #loan_list is the landing page
    path('', views.loan_list, name='loan_list'),
    path('<int:pk>/detail/', views.loan_detail, name='loan_detail'),
    path('create/', views.loan_create, name='loan_create'),
    path('<int:pk>/edit/', views.loan_update, name='loan_update'),
    path('<int:pk>/delete/', views.loan_delete, name='loan_delete'),
    path('currency/set', views.set_currency, name='set_currency'),
    path('export_csv/', views.export_csv, name='export_csv'),
]