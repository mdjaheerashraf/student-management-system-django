from django.urls import path
from django.contrib.auth import views as auth_views
from .import views

urlpatterns = [
    path('',views.home, name='home'),
    path('register/',views.register,name='register'),
    path('login/',views.login_admin,name='login'),
    path('password-reset/',auth_views.PasswordResetView.as_view(template_name='student/password_reset.html'),name='password_reset'),
    path('password-reset/done/',auth_views.PasswordResetDoneView.as_view(template_name='student/password_reset_done.html'),name='password_reset_done'),
    path('reset/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name='student/password_reset_confirm.html'),name='password_reset_confirm'),
    path('reset/done/',auth_views.PasswordResetCompleteView.as_view(template_name='student/password_reset_complete.html'),name='password_reset_complete'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),
    path('add/',views.add_student,name='add_student'),
    path('update/<int:id>/',views.update_student, name='update_student'),
    path('delete/<int:id>/',views.delete_student, name='delete_student'),
    path('student/<int:id>/',views.student_detail,name='student_detail'),
    path('export/', views.export_students, name='export_students'),
    path('import/', views.import_students, name='import_students'),
    path('download-template/',views.download_template,name='download_template'),
    
]