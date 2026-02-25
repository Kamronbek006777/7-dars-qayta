from django.urls import path

from .views import *

urlpatterns = [
    path("",home,name="home"),
    path("categories/<int:category_id>/",service_by_category,name="service_by_category"),
    path("mechanics/<int:mechanic_id>/",service_by_mechanic,name="service_by_mechanic"),
    path("services/<int:service_id>/",service_detail,name="services_detail"),
    path("create_service/",create_service,name="service_crt"),
    path("create_category/",create_category,name="category_crt"),
    path("create_mechanic/",create_mechanic,name="mechanic_crt"),
]
