import jwt
from django.conf import settings
from django.contrib.auth import get_user_model
from django.shortcuts import render
# from django.http import JsonResponse from products import products
from .models import Product,Order,OrderItem,ShippingAddress
from rest_framework.response import Response # type: ignore
from rest_framework.decorators import api_view,permission_classes,authentication_classes # type: ignore
from .serializer import ProductSerializer,UserSerializer,UserSerializerWithToken,OrderItemSerializer,OrderSerializer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer # type: ignore
from rest_framework_simplejwt.views import TokenObtainPairView # type: ignore
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
# for email purpose and cerifying the email
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_decode,urlsafe_base64_encode
from django.utils.encoding import force_str, smart_str
import django.utils.encoding
django.utils.encoding.force_text = django.utils.encoding.force_str
django.utils.encoding.smart_text = django.utils.encoding.smart_str

from django.utils.encoding import force_bytes,force_text,DjangoUnicodeDecodeError
from django.core.mail import EmailMessage
from django.conf import settings
from django.views.generic import View
from .utils import TokenGenerator,generate_token
from rest_framework import status # type: ignore
from rest_framework.permissions import IsAuthenticated,IsAdminUser # type: ignore
from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.shortcuts import get_object_or_404
from .models import Product, Order, OrderItem, ShippingAddress
# Import matching your exact singular file name
# from .serializer import OrderSerializer 
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.authentication import BaseAuthentication
# Add this exact line with your other imports at the top of views.py
from rest_framework.exceptions import AuthenticationFailed
from django.http import HttpResponse
from django.views.decorators.clickjacking import xframe_options_exempt

from django.shortcuts import render
# from django.http import JsonResponse
# from .products import products
from .models import Product,Order,OrderItem,ShippingAddress
from rest_framework.response import Response
from rest_framework.decorators import api_view,permission_classes
from .serializer import ProductSerializer,UserSerializerWithToken,OrderItemSerializer,UserSerializer,ShippingAddressSerializer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer # type: ignore
from rest_framework_simplejwt.views import TokenObtainPairView # type: ignore
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

# for email purpose and cerifying the email
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_decode,urlsafe_base64_encode
from django.utils.encoding import force_bytes,force_text,DjangoUnicodeDecodeError
from django.core.mail import EmailMessage
from django.conf import settings
from django.views.generic import View
from .utils import TokenGenerator,generate_token

from rest_framework.permissions import IsAuthenticated,IsAdminUser

from rest_framework import status


# Create your views here.
@api_view(['GET'])
def getRoutes(request):
    myapis=[
        {"products":'http://127.0.0.1:8000/api/products',
         "product":'http://127.0.0.1:8000/api/product/1',
        "login":"http://127.0.0.1:8000/api/users/login",
        "signup":"http://127.0.0.1:8000/api/users/register",
        "userLogin":"http://127.0.0.1:8000/api/orders/add"
         }
    ]
    return Response(myapis)

# class MyTokenObtainPairSerializer(TokenObtainPairSerializer):

#     permission_classes = [AllowAny]
#     authentication_classes = []

#     def post(self, request):

#         username = request.data.get('user.email')
#         password = request.data.get('user.password')

#         user = authenticate(
#             username=username,
#             password=password
#         )

#         if user is not None and user.is_active:

#             refresh = RefreshToken.for_user(user)

#             return Response({
#                 'id': user.id,
#                 'username': user.name,
#                 'email': user.email,
#                 'access': str(refresh.access_token),
#                 'refresh': str(refresh),
#             }, status=status.HTTP_200_OK)
            
            
@api_view(['GET'])
@permission_classes([AllowAny])
def getProducts(request):
    products=Product.objects.all()
    serialize=ProductSerializer(products,many=True)
    return Response(serialize.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def getProduct(request,pk):
    
    print("Requested ID:",pk)
    
    product=Product.objects.get(_id=pk)
    
    serializer=ProductSerializer(product,many=False)
    
    # product =Product.objects.filter(_id=pk).first()
    
    if product is None:
        return Response(
            {'detail':'Product not found'},
            status=404
        )
    
    # serializer=ProductSerializer(product,many=False)
    # return Response(serializer.data)
#   try:
      
    # print("Requested Product ID:",pk)
    
    # 'Product'=('_id'),
    # 'uid':urlsafe_base64_encode(force_bytes(_id.pk)),
    # 'token':generate_token.make_token(_id)
    return Response(serializer.data)

#  except Product.DoesNotExist:
 
    # return Response(
        #   {'detail':'Product not found'},
        #   status=status.HTTP_404_NOT_FOUND
            #    )
# class MyTokenObtainPairSerializer(TokenObtainPairView):
#     @classmethod
#     def get_token(cls, user):
#         token = super().get_token(user)

#         # Add custom claims
#         token['username'] = user.username
#         token['email'] = user.email
#         # ...

#         return token
    
class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    # permission_classes=[IsAuthenticated]
    def validate(self,attrs):
        data=super().validate(attrs)
        serializer=UserSerializerWithToken(self.user).data
        for k,v in serializer.items():
            data[k]=v
        return data


class MyTokenObtainPairView(TokenObtainPairView):
    # permission_classes=[IsAuthenticated]
    serializer_class=MyTokenObtainPairSerializer
    

@api_view(['POST'])
def registerUser(request):
    data=request.data

    try:
        user=User.objects.create(first_name=data['fname'],
        last_name=data['lname'],username=data['email'],
        email=data['email'],password=make_password(data['password']),is_active=False)
        
        email_subject="Activate your account"
        message=render_to_string('activate.html',{
            'user':user,
            'domain':'127.0.0.1:8000/',
            'uid':urlsafe_base64_encode(force_bytes(user.pk)),
            'token':generate_token.make_token(user)
         }
        )
        # email_message=EmailMessage(email_subject,message,settings.EMAIL_HOST_USER,[data['email']])
        # email.message.send()
        
        message={"details":f"An email has been sent to your email address. Please click the link in email for account activation {message}"}
        return Response(message)
    except Exception as e:
        message={"details":f"Signup is failed {e}"}
        return Response(message)
    
    
class ActivateAccountView(View):
    def get(self,request,uidb64,token):
        try:
            uid=force_text(urlsafe_base64_decode(uidb64))
            user=User.objects.get(pk=uid)
        except Exception as identifier:
            user=None
        if user is not None and generate_token.check_token(user,token):
            user.is_active=True
            user.save()
            # message={"details":"Account activated successfully"}
            return render(request,'activatesuccess.html')  # Render a success template
        else:
            # message={"details":"Activation link is invalid"}
            return render(request,'activatefail.html')  # Render a failure template
        
        
        
User = get_user_model()

# class CustomJWTAuthentication(BaseAuthentication):
#     def authenticate(self, request):
#         auth_header = request.headers.get('Authorization')
#         if not auth_header:
#             return None

#         try:
#             # 1. Split header (Handles both 'Bearer <token>' and 'Token <token>')
#             parts = auth_header.split()
#             if len(parts) != 2:
#                 raise AuthenticationFailed('Invalid authorization header format.')
            
#             token = parts[1]

#             # 2. Decode the token payload safely
#             # Note: Simple JWT stores the user id in the 'user_id' claim
#             payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
#             user_id = payload.get('user_id') or payload.get('id')
            
#             if not user_id:
#                 raise AuthenticationFailed('Token missing user identity.')

#             # 3. Fetch the database user profile
#             user = User.objects.get(id=user_id)
#             return (user, token)

#         except jwt.ExpiredSignatureError:
#             raise AuthenticationFailed('Token has expired.')
#         except (jwt.DecodeError, User.DoesNotExist):
#             raise AuthenticationFailed('Invalid token signature or user not found.')

#     def enforce_csrf(self, request):
#         return None  # Skip CSRF check completely
# @xframe_options_exempt
# def ok_to_load_in_a_frame(request):
#     return HttpResponse("This page is safe to load in a frame on any site.")
# @api_view(['POST'])
# def getRoutes(request):
#     myapis=[
#         {"userLogin":"http://127.0.0.1:8000/api/orders/add"
#          }
#     ]
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# # def AddOrderItems(addOrderItems):

# def addOrderItems(request):
#     # print("ORDER API CALLED")
#     # print("USER:", request.user)
#     # print("AUTH:", request.auth)
 
#     user = request.user
#     data = request.data
#     # user=user,
#     # data=data,
#     orderItems=request.data.get['orderItems',[]],
    
#     if orderItems and len(orderItems)==0:
#         return Response({'details':"No Order Items"},status=status.HTTP_400_BAD_REQUEST)
#     # print(data)
#     # 1. Create Order
#     order=Order.objects.create(
#         user=request.user,
#         #  paymentMethod=request('paymentMethod'),
#          paymentMethod=request.POST.get('Cash on Delivery'),
#         taxPrice=['taxPrice'],
#         shippingPrice=['shippingPrice'],
#         totalPrice=['totalPrice']
#     )

#     # 2. Shipping Address 
#     shipping=ShippingAddress.objects.create(
#         order=order,
#         address=data['shippingAddress']['address'],
#         city=data['shippingAddress']['city'],
#         postalCode=data['shippingAddress']['postalCode'],
#         country=data['shippingAddress']['country']

#     )

#     # 3. Create order items ad set oorder-orderitem relationship
#     print(orderItems)
#     for i in orderItems:
#         print(i['product'])
#         product=Product.objects.get(_id=i['product'])
#         item=OrderItem.objects.create ( product=product,
#             order=order,
#             name=product.name,
#             qty=i['qty'],
#             price=i['price'],
#             image=product.image.url
#         )
   
#         # update the stock

#     product.countInStock-=item.qty
#     product.save()
#     serializer=OrderSerializer(order,many=False)
#     return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def addOrderItems(request):

    user = request.user
    data = request.data

    # Get order items
    orderItems = data.get('orderItems', [])

    if not orderItems:
        return Response(
            {'details': 'No Order Items'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # 1. Create Order
    order = Order.objects.create(
        user=user,
        paymentMethod=( 'Cash on Delivery'),
        taxPrice=data.get('taxPrice', 0),
        shippingPrice=data.get('shippingPrice', 0),
        totalPrice=data.get('totalPrice', 0)
    )

    # 2. Create Shipping Address
    shippingData = data.get('shippingAddress', {})

    ShippingAddress.objects.create(
        order=order,
        address=shippingData.get('address', ''),
        city=shippingData.get('city', ''),
        postalCode=shippingData.get('postalCode', ''),
        country=shippingData.get('country', '')
    )
    for i in orderItems:

     product = Product.objects.get(_id=i['product'])

    qty = int(i.get('qty') or 0)

    # Handle NULL stock
    if  product.countInStock is None:
        product.countInStock = 0
        product.save(update_fields=['countInStock'])

    availableStock = product.countInStock

    if qty <= 0:
        return Response(
            {'details': 'Invalid quantity'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Existing stock validation
    if availableStock < qty:
        return Response(
            {
                'details': 'Insufficient stock',
                'availableStock': availableStock,
                'requestedQty': qty
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # 3. Create Order Items and update stock
    # for i in orderItems:

        # product = Product.objects.get(_id=i['product'])

    item = OrderItem.objects.create(
            product=product,
            order=order,
            name=product.name,
            qty=i['qty'],
            price=i['price'],
            image=product.image.url
            # countInStock=product.countInStock
        )
     # Deduct stock
    product.countInStock = availableStock - qty
    product.save(update_fields=['countInStock'])


    # This executes only after all items are successfully processed
    serializer = OrderSerializer(order, many=False)

    return Response(
    serializer.data,
    status=status.HTTP_201_CREATED
)
       

#         # Check available stock BEFORE deduction
#         if product.countInStock < qty
#         return Response(
#         {
#             'details': 'Insufficient stock. Available stock: '
#                        + str(product.countInStock)
#         },
#         status=status.HTTP_400_BAD_REQUEST
#     )

# # Deduct stock
#     product.countInStock -= qty

# # Save updated stock
#         product.save(update_fields=['countInStock'])
#         product.countInStock -= item.qty
#         product.save()# Get product
# product = Product.objects.get(_id=i['product'])
 # Update stock
 # # Get product
        # product = Product.objects.get(_id=i['product'])
        
          
# Convert requested quantity to integer
# qty = int(i.get('qty') or 0)

# If database stock is NULL, update it to zero
# if product.countInStock is None:
#     product.countInStock = 0
#     product.save(update_fields=['countInStock'])

# Get available stock
# availableStock = int(product.countInStock or 0)

# Validate requested quantity
# if qty <= 0:
#     return Response(
#         {'details': 'Invalid order quantity'},
#         status=status.HTTP_400_BAD_REQUEST
#     )

# Check available stock
# if availableStock < qty:
#     return Response(
#         {
#             'details': 'Insufficient stock',
#             'availableStock': availableStock,
#             'requestedQty': qty
#         },
#         status=status.HTTP_400_BAD_REQUEST
#     )

# # Deduct stock
# product.countInStock = availableStock - qty
# product.save(update_fields=['countInStock'])

    # # 4. Serialize Order
    # serializer = OrderSerializer(order, many=False)
    # return Response(
    #     serializer.data,
    #     status=status.HTTP_201_CREATED
    # )
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getMyOrders(request):
    user=request.user
    orders=user.order_set.all()
    serializer=OrderSerializer(orders,many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAdminUser])
def getOrders(request):
    orders=Order.objects.all()
    serializer=OrderSerializer(orders,many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getOrderById(request,pk):
    user=request.user

    try:
        order=Order.objects.get(_id=pk)
        if user.is_staff or order.user==user:
            serializer=OrderSerializer(order,many=False)
            return Response(serializer.data)
        else:
            return Response({'details':"Not authorized to view this order"},status=status.HTTP_400_BAD_REQUEST)
    except:
        return Response({
            'details':'Order does not exist'
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAdminUser])
def createProduct(request):
    user=request.user

    product=Product.objects.create(
        user=user,
        name='Sample Name',
        price=0,
        brand='Sample Brand',
        countInStock=0,
        category='Sample Category',
        description=''
    )
    serializer=ProductSerializer(product,many=False)
    return Response(serializer.data)

@api_view(['PUT'])
@permission_classes([IsAdminUser])
def updateProduct(request,pk):
    data=request.data
    product=Product.objects.get(_id=pk)
    product.name=data['name']
    product.price=data['price']
    product.brand=data['brand']
    product.countInStock=data['countInStock']
    product.category=data['category']
    product.description=data['description']
    product.save()
    serializer=ProductSerializer(product,many=False)
    return Response(serializer.data)



@api_view(['POST'])
def uploadImage(request):
    data=request.data
    product_id=data['product_id']
    product=Product.objects.get(_id=product_id)
    product.image=request.FILES.get('image')
    product.save()
    return Response('Image was Uploaded')


# @api_view(['POST'])
# @permission_classes([IsAdminUser])
# def uploadImage(request):
#     data=request.data
#     product_id=data['product_id']
#     product=Product.objects.get(_id=product_id)
#     product.image=request.FILES.get('image')
#     product.save()
#     return Response({'Image was Uploaded','image: product.image.url'})


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def deleteProduct(request,pk):
    product=Product.objects.get(_id=pk)
    product.delete()
    return Response('Product Deleted....')


@api_view(['GET'])
@permission_classes([IsAdminUser])
def getUsers(request):
    users=User.objects.all()
    serializer=UserSerializer(users,many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getUserById(request, pk):
    user=User.objects.get(id=pk)
    serializer=UserSerializer(user,many=False)
    return Response(serializer.data)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getUserProfile(request):
    user=request.user
    serializer=UserSerializer(user,many=False)
    return Response(serializer.data)



@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def updateUserProfile(request):
    user=request.user
    serializer=UserSerializerWithToken(user,many=False)
    data=request.data
    user.first_name=data['fname']
    user.last_name=data['lname']
    if data['password']!='':
        user.password=make_password(data['password'])
    user.save()
    return Response(serializer.data)



@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def deleteUser(request, pk):
    user=User.objects.get(id=pk)
    # data=request.data
    # user.is_staff=data['isAdmin']
    user.delete()
    return Response("User is Deleted...")

@api_view(['PUT'])
@permission_classes([IsAdminUser])
def updateUser(request,pk):
    user=User.objects.get(id=pk)
    data=request.data

    user.first_name=data['first_name']
    user.email=data['email']
    user.is_staff=data['isAdmin']
    user.save()
    serializer=UserSerializer(user,many=False)
    return Response(serializer.data)
