from django.shortcuts import render, get_list_or_404, get_object_or_404
from rest_framework.decorators import api_view
from .models import Post, Category
from .serializers import PostSerializer, PostDetailSerializer, CategorySerializer
from rest_framework.response import Response
from rest_framework import status


@api_view(["GET"])
def post_list(request):
    posts = Post.objects.filter(is_draft=False)
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    serializer = PostDetailSerializer(post)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["POST"])
def post_create(request):
    title = request.data.get("title")
    description = request.data.get("description")
    category_id = request.data.get("category_id")
    image = request.data.get("image")
    is_draft = request.data.get("is_draft")

    category = get_object_or_404(Category, id=category_id)

    post = Post.objects.create(
        title=title,
        description=description,
        category=category,
        image=image,
        is_draft=is_draft,
    )

    serializer = PostSerializer(post)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["PUT"])
def update_post(request):
    slug = request.data.get("slug")
    title = request.data.get("title")
    description = request.data.get("description")
    category_id = request.data.get("category_id")
    image = request.data.get("image")
    is_draft = request.data.get("is_draft")

    post = get_object_or_404(Post, slug=slug)
    category = get_object_or_404(Category, id=category_id)

    post.title = title
    post.description = description
    post.category = category
    post.image = image
    post.is_draft = is_draft

    # save to database
    post.save()

    serializer = PostSerializer(post)
    return Response(
        {
            "message": "post updated successfully",
            "data": serializer.data,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["DELETE"])
def delete_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    post.delete()
    return Response(
        {"message": "post has been deleted successfully"},
        status=status.HTTP_204_NO_CONTENT,
    )


@api_view(["GET"])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def category_detail(request, id):
    category = get_object_or_404(Category, id=id)
    serializer = CategorySerializer(category)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["POST"])
def category_create(request):
    id = request.data.get("id")
    name = request.data.get("name")
    category = Category.objects.create(name=name)
    serializer = CategorySerializer(category)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["PUT"])
def category_update(request):
    id = request.data.get("id")
    name = request.data.get("name")
    category = get_object_or_404(Category, id=id)
    category.name = name
    category.save()
    serializer = CategorySerializer(category)
    return Response(serializer.data)


@api_view(["DELETE"])
def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return Response(
        "Category has been deleted successfully", status=status.HTTP_204_NO_CONTENT
    )
