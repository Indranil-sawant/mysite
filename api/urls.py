from django.urls import path

from . import views

urlpatterns = [
    path("blogposts/",views.BlogPostListCreate.as_view(),name="blogpost_view-create"),

    path("blogposts/<int:pk>/",views.BlogPostCRUD.as_view(),name="blogpost_edit"),

]
