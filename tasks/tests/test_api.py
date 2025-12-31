import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from tasks.models import Task

@pytest.mark.django_db
def test_create_task():
    client = APIClient()
    url = reverse('task-list')   # ✅ DRF router name

    response = client.post(url, {
        'title': 'Test Task',
        'description': 'Testing',
        'status': 'pending'
    }, format='json')

    assert response.status_code == 201
    assert Task.objects.count() == 1


@pytest.mark.django_db
def test_get_tasks():
    Task.objects.create(title='Sample Task')

    client = APIClient()
    url = reverse('task-list')   # ✅ DRF router name
    response = client.get(url)

    assert response.status_code == 200
    assert len(response.data) == 1
