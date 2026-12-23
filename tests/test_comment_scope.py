import pytest
from rest_framework import status


@pytest.mark.django_db
@pytest.mark.parametrize('method', ['get', 'put', 'patch', 'delete'])
def test_comment_must_belong_to_post(
    user_client, post_2, comment_1_post, method
):
    url = f'/api/v1/posts/{post_2.pk}/comments/{comment_1_post.pk}/'
    original = comment_1_post.text
    request = getattr(user_client, method)
    if method in ('put', 'patch'):
        response = request(url, {'text': 'Changed'}, format='json')
    else:
        response = request(url)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    comment_1_post.refresh_from_db()
    assert comment_1_post.text == original


@pytest.mark.django_db
def test_cannot_delete_another_users_comment(user_client, comment_2_post):
    url = (f'/api/v1/posts/{comment_2_post.post_id}/comments/'
           f'{comment_2_post.pk}/')
    response = user_client.delete(url)
    assert response.status_code == status.HTTP_403_FORBIDDEN
    comment_2_post.refresh_from_db()
