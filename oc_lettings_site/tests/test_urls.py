from django.urls import resolve, reverse


def test_oc_lettings_site_index_url_reverse():
    path = reverse('index')
    assert path == '/'

def test_oc_lettings_site_index_url_resolve():
    match = resolve('/')
    assert match.view_name == 'index'

def test_lettings_urls_included():
    match = resolve('/lettings/')
    assert match.view_name == 'lettings:index'

def test_profiles_urls_included():
    match = resolve('/profiles/')
    assert match.view_name == 'profiles:index'

def test_admin_url_resolve():
    match = resolve('/admin/')
    assert match.view_name == 'admin:index'