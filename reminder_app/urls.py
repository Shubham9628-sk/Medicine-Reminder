from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('medicines/', views.medicines, name='medicines'),
    path('add/',views.add_medicine, name='add_medicine'),
    path('delete/<int:id>/',views.delete_medicine,name='delete_medicine'),
    path('update/<int:id>/',views.update_medicine,name='update_medicine'),
    path('register/',views.register, name='register'),
    path('login/',views.user_login, name='login'),
    path('logout/',views.user_logout, name='logout'),
    path('export/pdf/', views.export_pdf, name='export_pdf'),
    path('export/excel/', views.export_excel, name='export_excel'),
    path('dark-mode/', views.toggle_dark_mode, name='toggle_dark_mode'),
    path('profile/', views.profile, name='profile'),
    path('whatsapp-reminder/',views.whatsapp_reminder, name='whatsapp_reminder'),
    path('send-reminder/', views.send_reminder, name='send_reminder'),
    path('medicine-search/',views.medicine_search,name='medicine_search'),
    path('report/', views.medicine_report, name='report'),
    path('edit/<int:medicine_id>/', views.edit_medicine, name='edit_medicine'),
    path('analytics/',views.analytics,name='analytics'),   
    # path('taken/<int:id>/', views.mark_taken, name='mark_taken'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    # path('',views.dashboard, name='dashboard'),
]