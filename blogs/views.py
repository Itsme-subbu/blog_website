from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse
from .models import Blog, Category

# Create your views here.
def path_by_category(request,category_id):
    #filter the date or blogs by using the category_id 
    posts=Blog.objects.filter(category=category_id,status="Published")
    #use try-except when we want to do some custom action if the category does not exists
    try:
        category= Category.objects.get(id=category_id)
    except:
        return redirect('home')
    
    #use get_object_or_404 when we want to show the 404 error page if the category does not exists
    #category=get_object_or_404(Category,pk=category_id)    

    context={
        'posts':posts,
        'category':category,
    }
    return render(request,'path_by_category.html',context)