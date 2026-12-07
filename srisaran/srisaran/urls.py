
from django.contrib import admin
from django.urls import path, re_path
from django.views.static import serve
from django.views.generic import RedirectView
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),

    # Open restaurant homepage
    path('', RedirectView.as_view(url='/index.html', permanent=False)),

    # Serve HTML, CSS and images from the static folder
    re_path(
        r'^(?P<path>.*)$',
        serve,
        {'document_root': settings.BASE_DIR / 'softapp' / 'static'}
    ),
]
