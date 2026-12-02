from django.urls import path

from . import views
from django.conf.urls.static import static
from django.conf import settings
urlpatterns = [
    path('', views.index, name='index'), # name is used to refer to this URL in templates and views
    path('<slug:meetup_slug>/success', views.confirm_registration, name='confirm-registration'),
    path('<slug:meetup_slug>/', views.meetup_details, name='meetup-details'), # slug is a variable that will be passed to the view function
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)