from django.shortcuts import render,HttpResponse

# Create your views here.
def index(request):
    content = {
        'movies':['whiplash','southpaw','conjuring']
    }
    return render(request,'movies/index.html',content)
def about(request):
    return render(request,'movies/about.html',{})
