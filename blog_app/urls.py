from django.urls import path
from . import views


urlpatterns = [
    path("posts", views.post_list, name="posts"),
    path("post/<slug:slug>", views.post_detail, name="post_detail"),
    path("categories", views.category_list, name="categories"),
    path("category/<int:id>", views.category_detail, name="category"),
    path("post_create/", views.post_create, name="post_create"),
    path("category_update", views.category_update, name="category_update"),
]
