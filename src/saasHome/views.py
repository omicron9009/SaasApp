from django.shortcuts import render
from django.http import HttpResponse 
import pathlib
from visits.models import PageVisit

this_dir = pathlib.Path(__file__).resolve().parent

def home_view(request,*args,**kwargs):
    return about_view(request,*args,**kwargs)


def about_view(request,*args,**kwargs):
    query_set = PageVisit.objects.all()
    page_query_set = PageVisit.objects.filter(path=request.path)
    my_title = "My Page"
    my_context={
        "page_title":my_title,
        "page_visit_count":page_query_set.count(),
        "total_visit_count":query_set.count()
    }
    path = request.path
    print(path)

    html_templater="home.html"
    PageVisit.objects.create(path=request.path)
    return render(request,html_templater,my_context)


def my_old_home_page_view(request,*args,**kwargs):
    my_title = "My Page"
    my_context={
        "page_title":my_title
    }
    html_=""" 
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <h1>{page_title} anything?</h1>
</body>
</html>""".format(**my_context)
    # html_file_path = this_dir / "home.html"
    # html_ = html_file_path.read_text()
    return HttpResponse(html_)