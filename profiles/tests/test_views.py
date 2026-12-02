import pytest
from django.contrib.auth.models import User
from django.test import Client
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed

from profiles.models import Profile


@pytest.mark.django_db
def test_index_view():
    client = Client()
    path = reverse('profiles:index')
    response = client.get(path)
    assert response.status_code == 200
    assertTemplateUsed(response, "profiles/index.html")

@pytest.mark.django_db
def test_profile_view():
    client = Client()
    user = User.objects.create_user(username='jdoe', password='secret123', first_name='John', last_name='Doe')
    profile = Profile.objects.create(user=user, favorite_city='Paris')
    path = reverse('profiles:profile', kwargs={'username': profile.user.username})
    response = client.get(path)
    content = response.content.decode()

    assert 'John' in content
    assert 'Doe' in content
    assert 'Paris' in content
    assert response.status_code == 200
    assertTemplateUsed(response, "profiles/profile.html")