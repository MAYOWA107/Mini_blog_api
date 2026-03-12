from django.db import models
from django.contrib.auth import get_user_model
from django.utils.text import slugify
from django.utils import timezone

user = get_user_model()


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Post(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField()
    slug = models.CharField(max_length=200, null=True, blank=True)
    author = models.ForeignKey(
        user, on_delete=models.SET_NULL, related_name="blog", null=True
    )
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="posts"
    )
    image = models.ImageField(upload_to="blog_img", blank=True, null=True)
    published_date = models.DateField(null=True, blank=True)
    is_draft = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-published_date"]

    def save(self, *args, **kwargs):
        base_slug = slugify(self.title)
        slug = base_slug
        count = 1
        while Post.objects.filter(slug=slug).exists():
            slug = f"{base_slug} - {count}"
            count += 1
        self.slug = slug

        if not self.is_draft and self.published_date is not None:
            self.published_date = timezone.now()

        super().save(*args, **kwargs)
