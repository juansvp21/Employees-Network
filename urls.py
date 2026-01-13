from django.urls import path
from . import views

urlpatterns = [
    path("employees/", views.employees_page, name="employees_page"),

    path("", views.home),
    path("get_all_employees/", views.get_all_employees),
    path("get_employees_by_id/api/<int:id>/", views.get_employees_by_id),
    path("update_employees_by_id/api/<int:id>/", views.update_employees_by_id),
    path("delete_employees_by_id/api/<int:id>/", views.delete_employees_by_id),
    path("save/", views.save_employees),
]
