from django.urls import path, include
from .views import UserListView, UserDetailView, UserCreateView, UserUpdateView, UserDeleteView, UserFormView

urlpatterns = [
    path('', UserListView.as_view(),name='user_list'),
    path("<int:pk>", UserDetailView.as_view(),name='user_detail'),
    path('create/', UserCreateView.as_view(),name='user_create'),
    path("update/<int:pk>",UserUpdateView.as_view(),name='user_update'),
    path("delete/<int:pk>",UserDeleteView.as_view(),name='user_delete'),
    path('form/', UserFormView.as_view(),name='user_form'),
    path("accounts/", include("django.contrib.auth.urls"))
]