Below is a minimal, clean, working example of how to upload a file or media file (image, video, etc.) in Django — no unnecessary complexity.

⚙️ Step 1: Project Setup

If you don’t have a Django project yet:

pip install django
django-admin startproject fileuploader
cd fileuploader
python manage.py startapp uploads

🧩 Step 2: Configure settings.py

Open fileuploader/settings.py and add:

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'uploads',   # 👈 add this
]

# File/media storage settings
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

🗃️ Step 3: Create Model in uploads/models.py
from django.db import models

class UploadedFile(models.Model):
    file = models.FileField(upload_to='uploads/')  # Stores inside MEDIA_ROOT/uploads/
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name


Then run:

python manage.py makemigrations
python manage.py migrate

🧠 Step 4: Create Simple Upload Form in uploads/forms.py
from django import forms
from .models import UploadedFile

class UploadForm(forms.ModelForm):
    class Meta:
        model = UploadedFile
        fields = ['file']

💡 Step 5: Add View in uploads/views.py
from django.shortcuts import render, redirect
from .forms import UploadForm

def upload_file(request):
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return render(request, 'upload_success.html', {'form': form})
    else:
        form = UploadForm()
    return render(request, 'upload.html', {'form': form})

🛣️ Step 6: Add URL in uploads/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_file, name='upload_file'),
]


Now include it in your project’s main fileuploader/urls.py:

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('uploads.urls')),  # 👈 include app routes
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

🎨 Step 7: Create Templates
uploads/templates/upload.html
<!DOCTYPE html>
<html>
<head>
    <title>Upload File</title>
</head>
<body>
    <h2>Upload a File</h2>
    <form method="post" enctype="multipart/form-data">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit">Upload</button>
    </form>
</body>
</html>

uploads/templates/upload_success.html
<!DOCTYPE html>
<html>
<head>
    <title>Upload Successful</title>
</head>
<body>
    <h2>File Uploaded Successfully ✅</h2>
    <p><a href="/">Upload another</a></p>
</body>
</html>

▶️ Step 8: Run the Server
python manage.py runserver


Visit:
👉 http://127.0.0.1:8000/

Choose a file and upload — it’ll be saved under:

media/uploads/

✅ Optional Enhancements
Feature	How
Restrict file types	Validate file.content_type in form
Rename files uniquely	Override upload_to with custom function
Display uploaded files	Use {{ file.file.url }} in templates