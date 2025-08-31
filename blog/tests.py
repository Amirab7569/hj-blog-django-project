from django.test import TestCase
from .models import Post
from django.contrib.auth.models import User
from django.urls import reverse

class BlogPostTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create(username='testu')
        cls.post = Post.objects.create(
            title='test title',
            text='test decription',
            status = Post.STATUS_CHOICES[0][0],
            author =cls.user,
        )   
        cls.post2 = Post.objects.create(
            title='test title2',
            text='test decription2',
            status = Post.STATUS_CHOICES[1][0],
            author =cls.user,
        )   
        
    
    def test_post_title(self):
        post = self.post
        self.assertEqual(str(post.title), post.title)
        
    def test_post_detail(self):
        self.assertEqual(self.post.title, 'test title')
        
    def test_post_list_with_name(self):
        response = self.client.get(reverse('post-list'))
        self.assertEqual(response.status_code, 200)

    def test_post_list_url(self):
        response = self.client.get('/blog/')
        self.assertEqual(response.status_code, 200)

    def test_post_title_on_blog(self):
        response = self.client.get(reverse('post-list'))
        self.assertContains(response, self.post.title)

    def test_detail_url(self):
        response = self.client.get(f'/blog/{self.post.id}/')
        self.assertEqual(response.status_code, 200)
        
    def test_post_detail_with_name(self):
        response = self.client.get(reverse('post-detail', args=[self.post.id]))
        self.assertEqual(response.status_code, 200)

    def test_blog_post_detail(self):
        response = self.client.get(reverse('post-detail', args=[self.post.id]))
        self.assertContains(response, self.post.title)
        self.assertContains(response, self.post.text)

    def test_post_non_object_if_post_not_exist(self):
        response = self.client.get(reverse('post-detail', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_draft_post_not_show(self):
        response = self.client.get(reverse('post-list'))
        self.assertContains(response, self.post.title)
        self.assertNotContains(response, self.post2.title)
        
    def test_post_create(self):
        res = self.client.post(reverse('post-create'), {
            'title' : 'title from test.py',
            'text'  : 'text from test.py',
            'status': 'pub',
            'author': self.user.id,
        })
        self.assertEqual(res.status_code, 302)
        self.assertEqual(Post.objects.last().title, 'title from test.py')
        self.assertEqual(Post.objects.last().text, 'text from test.py')
        self.assertEqual(Post.objects.last().status, 'pub')
        self.assertEqual(Post.objects.last().author, self.user)
        
    def post_detail_update(self):
        res = self.client.post(reverse('post-update', args=[self.post2.id]), {
            'title' : 'test from test.py',
            'text' : 'text   from test.py',
            'status': 'pub',
            'author': self.post2.author.id,
        })
        
    def test_post_delete(self):
        res = self.client.post(reverse('post-delete', args=[self.post2.id]))
        self.assertEqual(res.status_code, 302)