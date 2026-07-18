from django.urls import path
from accounts import views
from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register/',view=views.student_sign_up,name='student_register'),
    path('signin/',view=views.student_sign_in,name='user_signin'),
    path('signout/',view=views.student_sign_out, name='user_signout'),
    path('changepassword/',view=views.change_password,name='change_password'),
    path('enrolled/',view=views.my_enrollment,name='my_enrollment'),

    # Forgot Password
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="accounts/password_reset/password_reset.html"
        ),
        name="password_reset",
    ),

    # Email Sent
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="accounts/password_reset/password_reset_done.html"
        ),
        name="password_reset_done",
    ),

    # Link From Email
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="accounts/password_reset/password_reset_confirm.html"
        ),
        name="password_reset_confirm",
    ),

    # Password Reset Complete
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="accounts/password_reset/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),

]
