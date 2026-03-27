from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from snippets import views

#the refactor here was adding as_view()
urlpatterns = [
    path("", views.api_root),
    path("snippets/", views.SnippetList.as_view(), name="snippet-list"),
    path("snippets/<int:pk>/", views.SnippetDetails.as_view(), name="snippet-detail"),
    path(
        "snippets/<int:pk>/highlight/",
        views.SnippetHighlight.as_view(),
        name="snippet-highlight"
         ),
    path("users/", views.UserList.as_view(), name="user-list"),
    path("users/<int:pk>/", views.UserDetail.as_view(), name="user-detail"),
]

#appending a set of formats in addition to existing URLs:
urlpatterns = format_suffix_patterns(urlpatterns)