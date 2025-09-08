from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    # Blog Categories
    path("blog/", views.category_view, {"category_name": "Stocks"}, name="stocks"),  
    path("blog/mutual-funds/", views.category_view, {"category_name": "Mutual Funds"}, name="mutual"),
    path("blog/personal-finance/", views.category_view, {"category_name": "Personal Finance"}, name="personal_finance"),
    path("blog/futures-options/", views.category_view, {"category_name": "Futures & Options"}, name="futures_options"),

    # Blog detail page
    path("blog/<int:blog_id>/", views.blog_detail, name="blog_detail"),

    # ✅ Auth pages
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),

    # ✅ Password reset flow (Django built-in)
    path("forgot-password/", 
         auth_views.PasswordResetView.as_view(template_name="trading_app/forgot_password.html"), 
         name="forgot_password"),
    path("password-reset-done/", 
         auth_views.PasswordResetDoneView.as_view(template_name="trading_app/password_reset_done.html"), 
         name="password_reset_done"),
    path("password-reset-confirm/<uidb64>/<token>/", 
         auth_views.PasswordResetConfirmView.as_view(template_name="trading_app/password_reset_confirm.html"), 
         name="password_reset_confirm"),
    path("password-reset-complete/", 
         auth_views.PasswordResetCompleteView.as_view(template_name="trading_app/password_reset_complete.html"), 
         name="password_reset_complete"),

    # Partner Program (OTP flow)
    path("partner/", views.partner, name="partner"),  
    path("verify-otp/", views.verify_otp, name="verify_otp"),           
    path("partner_success/", views.partner_success, name="partner_success"), 
]
