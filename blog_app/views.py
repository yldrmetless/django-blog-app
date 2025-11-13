from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from blog_app.models import *
from blog_app.paginations import PostPagination
from blog_app.serializers import PostListSerializer
# Create your views here.

class CreatePostView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        title = request.data.get('title')
        content = request.data.get('content')

        # 🔸 Basit validation kontrolleri
        if not title or not title.strip():
            return Response(
                {'error': 'Title field is not be an empty.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not content or not content.strip():
            return Response(
                {'error': 'Content field is not be an empty.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 🔸 Yeni post oluştur
        post = Post.objects.create(
            title=title.strip(),
            content=content.strip(),
            author=request.user
        )

        return Response(
            {
                'message': 'Post created succesfully.',
                'response': {
                    'id': post.id,
                    'title': post.title,
                    'content': post.content,
                    'author': request.user.username,
                    'created_at': post.created_at,
                }
            },
            status=status.HTTP_201_CREATED
        )
    

class PostListView(APIView):
    permission_classes = [IsAuthenticated]
    pagination_class = PostPagination

    def get(self, request):
        posts = Post.objects.filter(is_deleted=False).order_by('-created_at')
        serializer = PostListSerializer(posts, many=True)

        return Response({'status': 200, 'response': serializer.data}, status=status.HTTP_200_OK)
    

class PostDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        try:
            post = Post.objects.get(id=id, is_deleted=False)
        except Post.DoesNotExist:
            return Response(
                {'message': 'Post not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = PostListSerializer(post)

        return Response({'status': 200, 'response': serializer.data}, status=status.HTTP_200_OK)
    
    def patch(self, request, id):
        try:
            post = Post.objects.get(id=id, is_deleted=False)
        except Post.DoesNotExist:
            return Response(
                {'message': 'Post not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        user = self.request.user
        if post.author != user:
            return Response(
                {'message': 'You are not authorized to update this post.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        
        title = request.data.get('title')
        content = request.data.get('content')
        is_deleted = request.data.get('is_deleted')


        fields_to_update = []

        if title and title.strip():
            post.title = title.strip()
            fields_to_update.append("title")

        if content and content.strip():
            post.content = content.strip()
            fields_to_update.append("content")

        if isinstance(is_deleted, bool):
            post.is_deleted = is_deleted
            fields_to_update.append("is_deleted")

        post.save(update_fields=fields_to_update)

        serializer = PostListSerializer(post)

        return Response(
            {
                'message': 'Post updated successfully.',
                'response': serializer.data
            },
            status=status.HTTP_200_OK
        )