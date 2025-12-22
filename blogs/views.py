from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse ,HttpResponseRedirect
from .models import Blog, Category , Comment
from django.db.models import Q

# Create your views here.
def path_by_category(request,category_id):
    #filter the date or blogs by using the category_id 
    posts=Blog.objects.filter(category=category_id,status="Published")
    #use try-except when we want to do some custom action if the category does not exists
    #try:
    #    category= Category.objects.get(id=category_id)
    #except:
    #    return redirect('home')
    
    #use get_object_or_404 when we want to show the 404 error page if the category does not exists
    category=get_object_or_404(Category,pk=category_id)    

    context={
        'posts':posts,
        'category':category,
    }
    return render(request,'path_by_category.html',context)


def blogs(request,slug):
    single_blog=get_object_or_404(Blog,slug=slug,status="Published")
    
    if request.method == "POST":
        comment = Comment()
        comment.user=request.user
        comment.blog = single_blog
        comment.comment = request.POST['comment']
        comment.save()
        return HttpResponseRedirect(request.path_info)

    #comments
    comments = Comment.objects.filter(blog=single_blog)
    comments_count = comments.count()

    context={
        'single_blog': single_blog,
        'comments':comments,
        'comments_count':comments_count,
    }
    return render(request,'blog.html',context)


def search(request):
    keyword = request.GET.get('keyword')
    blogs = Blog.objects.filter(Q(title__icontains=keyword)| Q(short_description__icontains=keyword) | Q(blog_body__icontains=keyword), status = "Published")
    context = {
        'blogs' : blogs,
        'keyword':keyword,
    }
    return render(request, 'search.html', context)