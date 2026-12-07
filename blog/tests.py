from django.test import TestCase
from django.urls import reverse

from .models import Category, Comment, Post


class BlogViewsTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="django")
        self.post = Post.objects.create(title="First post", body="Hello")
        self.post.categories.add(self.category)

    def test_index_lists_posts(self):
        response = self.client.get(reverse("blog_index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "First post")

    def test_category_page(self):
        response = self.client.get(reverse("blog_category", args=["django"]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "First post")

    def test_detail_page_and_comment(self):
        url = reverse("blog_detail", args=[self.post.pk])
        self.assertContains(self.client.get(url), "First post")
        response = self.client.post(url, {"author": "Anas", "body": "Nice post"})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Comment.objects.filter(post=self.post, author="Anas").exists())
