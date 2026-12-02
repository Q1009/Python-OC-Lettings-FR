import pytest
from django.contrib.auth.models import User
from django.urls import resolve, reverse

from profiles.models import Profile


def test_profile_index_url_reverse():
    path = reverse('profiles:index')
    assert path == '/profiles/'

def test_profile_index_url_resolve():
    match = resolve('/profiles/')
    assert match.view_name == 'profiles:index'

@pytest.mark.django_db
def test_profile_profile_url():
    user = User.objects.create_user(username='jdoe', password='secret123')
    profile = Profile.objects.create(user=user, favorite_city='Paris')
    path = reverse('profiles:profile', kwargs={'username': profile.user.username})
    assert path == '/profiles/jdoe/'

    match = resolve(path)
    assert match.view_name == 'profiles:profile'
    assert match.kwargs == {'username': 'jdoe'}