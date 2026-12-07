from django.test import TestCase
from django.urls import reverse

from .models import project


class ProjectViewsTests(TestCase):
    def setUp(self):
        self.item = project.objects.create(
            title="Portfolio", description="My site", technology="Django", image="img/p.png"
        )

    def test_index_lists_projects(self):
        response = self.client.get(reverse("project_index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Portfolio")

    def test_detail_page(self):
        response = self.client.get(reverse("project_detail", args=[self.item.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Portfolio")
