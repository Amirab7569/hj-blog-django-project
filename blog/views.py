from django.views import generic
from django.urls import reverse_lazy

from .models import Post 
from .froms import PostForm

class PostListView(generic.ListView):
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    
    def get_queryset(self):
        return Post.objects.filter(status='pub').order_by('-datetime_modified')


class PostDetailView(generic.DetailView):
    model = Post
    context_object_name = 'post'
    template_name = 'blog/post_detail.html'


class PostCreateView(generic.CreateView):
    form_class = PostForm
    template_name = 'blog/post_create.html'


class PostUpdateView(generic.UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_create.html'
    

class PostDeleteView(generic.DeleteView):
    model = Post
    template_name = 'blog/post_delete.html'
    context_object_name = 'post'
    success_url = reverse_lazy('post-list')
        

"""  
FBV-list
def post_list(request):
    posts = Post.objects.filter(status='pub').order_by('-datetime_modified')
    context = {
        'posts' : posts
    }
    return render(request, 'blog/post_list.html', context)
    
FBV-detail
def post_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    context = {
        'post' : post
    }
    return render(request, 'blog/post_detail.html', context)

FBV-create
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post-list')
    else:
        form = PostForm()
    return render(request, 'blog/post_create.html', context={'form' : form})  

FBV-update
def post_update(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    form = PostForm(request.POST or None, instance=post)
    if form.is_valid():
        form.save()
        return redirect('post-list')
    return render(request, 'blog/post_create.html', context={'form' : form})

FBV-delete
def post_delete(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if request.method == 'POST':
        post.delete()
        return redirect('post-list')
    return render(request, 'blog/post_delete.html', context={'post' : post})
"""