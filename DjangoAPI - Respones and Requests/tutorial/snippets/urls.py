from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from snippets import views

urlpatterns = [
    path("snippets/", views.snippet_list, name="snippet_list"),
    path("snippets/<int:pk>/", views.snippet_detail, name="snippet_detail"),
]

#appending a set of formats in addition to existing URLs:
urlpatterns = format_suffix_patterns(urlpatterns)