
from django.contrib import admin
from django.urls import path
from . import views
from authentication import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

from authentication.admin import user_admin_site

urlpatterns = [
     path('admin/', admin.site.urls),
     path('user/', user_admin_site.urls),
     path('base/', views.BASE, name='base'),
     path('', views.INDEX, name='home'),
     path('Blog/', views.BLOG, name='blog'),
     path('SingleBlog/<str:id>', views.SINGLE_BLOG, name='single_blog'),
     path('about/', views.ABOUT, name='about'),
     path('contact/', views.CONTACT, name='contact'),
     
     # Authentication
     path('login/', auth_views.USER_LOGIN, name='login'),
     path('signup/', auth_views.USER_SIGNUP, name='signup'),
     path('admin-signup/', auth_views.ADMIN_SIGNUP, name='admin_signup'),
     path('logout/', auth_views.USER_LOGOUT, name='logout'),
]+static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
