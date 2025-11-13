from django.urls import path
from .views import *

urlpatterns = [
    path("create-post/", CreatePostView.as_view(), name="create-post"),

    path("post-list/", PostListView.as_view(), name="post-list"),

    path("post-detail/<int:id>", PostDetailView.as_view(), name="post-list-detail"),
]
