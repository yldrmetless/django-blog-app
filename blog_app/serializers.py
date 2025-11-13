from rest_framework import serializers
from blog_app.models import Post

class PostListSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username')
    author_first_name = serializers.CharField(source='author.first_name', read_only=True)
    author_last_name = serializers.CharField(source='author.last_name', read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author', 'author_first_name', 'author_last_name', 'created_at']