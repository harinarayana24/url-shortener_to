
from django.shortcuts import render, redirect, get_object_or_404
from .models import URL
from django.http import HttpResponse

def home(request):
    if request.method == 'POST':
        original = request.POST.get('original_url')
        obj = URL.objects.create(original_url=original)
        return render(request, 'home.html', {'short_url': request.build_absolute_uri('/') + obj.short_code})
    return render(request, 'home.html')

def redirect_url(request, code):
    url_obj = get_object_or_404(URL, short_code=code)
    url_obj.clicks += 1
    url_obj.save()
    return redirect(url_obj.original_url)
