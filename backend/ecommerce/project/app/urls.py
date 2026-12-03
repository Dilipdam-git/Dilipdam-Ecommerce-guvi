from app import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
# from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    path('',views.getRoutes,name='getRoutes'),
    path('products/',views.getProducts,name='getProducts'),
    path('product/<int:pk>/',views.getProduct,name='getProduct'),
    path('users/login/',views.MyTokenObtainPairView.as_view(),name='token_obtain_pair'),
    # path('users/login/',TokenObtainPairView.as_view(), name='token_obtain_pair')
    path('users/register/',views.registerUser,name="register"),
    path('activate/<uidb64>/<token>/',views.ActivateAccountView.as_view(),name='activate'),
    path('orders/add/',views.addOrderItems,name='ordersadd'),
    path('orders/',views.getOrders,name='orders'),
    path('orders/myorders/',views.getMyOrders,name='myorders'),
    path('orders/<int:pk>/',views.getOrderById,name='user-order'),
    
    
    
    #admin urls
    path('products/create/',views.createProduct,name='product-create'),
    path('products/update/<int:pk>/',views.updateProduct,name='update-product'),
    path('products/delete/<int:pk>/',views.deleteProduct,name='product-delete'),
    path('products/upload/',views.uploadImage,name='image-upload'),
    
    
    
    
    
    path('users/getallusers/',views.getUsers,name='users'),
    path('users/update/<int:pk>/',views.updateUser,name='updateUser'),
    path('users/delete/<int:pk>/',views.deleteUser,name='deleteUser'),
    path('users/<int:pk>/',views.getUserById,name='getUserById'),
            
    path('users/profile/',views.getUserProfile,name='getUserProfile'),
    path('users/profile/update/',views.updateUserProfile,name='updateUserProfile')
]
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)