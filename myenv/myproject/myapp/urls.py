"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path("login",views.login,name="login"),
    path("",views.index,name="index"),
    path("shop",views.shop,name="shop"),
    path("cart",views.cart,name="cart"),
    path("shop_detail",views.shop_detail,name="shop_detail"),
    path("contact",views.contact,name="contact"),
    path("chackout",views.chackout,name="chackout"),
    path("notfound",views.notfound,name="404"),
    path("testimonial",views.testimonial,name="testimonial"),
    path("register",views.register,name="register"),
    path("createuser",views.createuser,name="createuser"),
    path("check",views.check,name="check"),

    # path("",views.admin_panel,name="admin_panel"),
    # path("crud",views.crud,name="crud"),


]

