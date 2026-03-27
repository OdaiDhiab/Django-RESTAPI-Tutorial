from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from snippets import views

#the refactor here was adding as_view()
urlpatterns = [
    path("snippets/", views.SnippetList.as_view(), name="snippet_list"),
    path("snippets/<int:pk>/", views.SnippetDetails.as_view(), name="snippet_detail"),
    path("users/", views.UserList.as_view()),
    path("users/<int:pk>/", views.UserDetail.as_view())
]

#appending a set of formats in addition to existing URLs:
urlpatterns = format_suffix_patterns(urlpatterns)