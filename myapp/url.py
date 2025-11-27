from django.urls import path
from .views import fruit_list, create_todo, get_Userbyid, update_todo,delete_todo,login_user,get_user,mailSend,create_user

urlpatterns = [
    # path('get/',get_todo,name='get_todo'),
    path('createfruit/',create_todo,name='create_todo'),
    path('get_byid/<int:pk>/',get_Userbyid,name='get_userbyid'),
    path('updatefruit/<int:pk>/',update_todo,name='update_todo'),
    path('deletefruit/<int:pk>/',delete_todo,name='delete_todo'),
    path('get/',fruit_list,name='get_fruit'),
    #login
     path('createuser/',create_user,name='create_user'),
    path('login/',login_user,name='login'),
    path('getuser/',get_user,name='get_login'),
    #email
    path('createmail/',mailSend,name='create_mail'),
               
]