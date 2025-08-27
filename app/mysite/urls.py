from django.urls import path
from django.shortcuts import render
from django.http import HttpResponse
from django.utils.html import escape
from django.conf import settings
from django.conf.urls.static import static
import os, uuid

MEDIA_ROOT = "/media"

def home(request):
    if request.method == "POST" and request.FILES.get("file"):
        f = request.FILES["file"]
        name = f"{uuid.uuid4()}_{escape(f.name)}"
        dest = os.path.join(MEDIA_ROOT, name)
        os.makedirs(MEDIA_ROOT, exist_ok=True)
        with open(dest, "wb+") as out:
            for chunk in f.chunks():
                out.write(chunk)
        return render(request, 'success.html')
    return render(request, 'upload.html')

def list_files(request):
    try:
        files = sorted(os.listdir(MEDIA_ROOT))
    except FileNotFoundError:
        files = []
    return render(request, 'files.html', {'files': files})

urlpatterns = [
    path("", home),
    path("files/", list_files),
]

# Serve static files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
