from rest_framework import serializers
from django.contrib.auth.models import User
from .models import(
Product,
 Order,
 OrderItem,
 ShippingAddress
)
from rest_framework_simplejwt.tokens import RefreshToken
from decimal import Decimal

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields='__all__'
# class UserSerializer(serializers.ModelSerializer):

#     _id = serializers.ReadOnlyField(source='id')
#     isAdmin = serializers.SerializerMethodField(read_only=True)

#     class Meta:
#         model = User
#         fields = [
#             'id',
#             '_id',
#             'username',
#             'email',
#             'first_name',
#             'last_name',
#             'isAdmin'
#         ]

#     def get_isAdmin(self, obj):
#         return obj.is_staff
    
# class UserSerializerWithToken(serializers.ModelSerializer):

#     def get_last_name(self, obj):
        #  return obj.last_name)
#     isAdmin = serializers.SerializerMethodField(read_only=True)
#     token = serializers.SerializerMethodField(read_only=True)

#     class Meta:
#         model = User
#         fields = [
#             'id',
#             '_id',
#             'username',
#             'email',
#             'first_name',
#             'last_name',
#             'isAdmin',
#             'token'
#         ]

#     def get_isAdmin(self, obj):
#         return obj.is_staff

#     def get_token(self, obj):
#         token = RefreshToken.for_user(obj)
#         return str(token.access_token)
    
class UserSerializer(serializers.ModelSerializer):
    _id = serializers.ReadOnlyField(source='id')
    first_name=serializers.SerializerMethodField(read_only=True)
    last_name=serializers.SerializerMethodField(read_only=True)
    _id=serializers.SerializerMethodField(read_only=True)
    isAdmin=serializers.SerializerMethodField(read_only=True)
    email=serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model=User
        fields=[
            'id',
            '_id',
            'username',
            'email',
            'first_name',
            'last_name',
            'isAdmin',
            
            ]
    
    def get_first_name(self, obj):
        return obj.first_name
    
    def get_last_name(self, obj):
        return obj.last_name
    
    def get_email(self,obj):
        return obj.email
    
    def get__id(self,obj):
        return obj.id

    def get_isAdmin(self,obj):
        return obj.is_staff
    
    # def create(self, obj):
    #    return obj.token

        
    def get_token(self,obj):
        token=RefreshToken.for_user(obj)
        return str(token.access_token)
       
class UserSerializerWithToken(UserSerializer):
    # _id = serializers.ReadOnlyField(source='id')
    isAdmin=serializers.SerializerMethodField(read_only=True)
    token=serializers.SerializerMethodField(read_only=True)
        #  return obj.last_name)
    
    # def get_token(self,obj):
    #     pass
    def get_first_name(self, obj):
         return obj.first_name
    class Meta:
        
        model=User
        
        fields=['id',
                '_id',
                'username',
                'email',
                'first_name',
                'last_name',
                'isAdmin',
                'token']


def get_isAdmin(self, obj):
        return obj.isAdmin

def get_token(self,obj):
        token=RefreshToken.for_user(obj)
        return str(token.access_token)
    
class UserSerializerWithToken(UserSerializer):
    token = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = User
        fields = [
            'id',
            '_id',
            'username',
            'email',
            'first_name',
            'last_name',
            'isAdmin',
            'token'
        ]

    def get_token(self, obj):
        token = RefreshToken.for_user(obj)
        return str(token.access_token)

      
class OrderItemSerializer(serializers.ModelSerializer):
    #   _id=serializers.SerializerMethodField(read_only=True)
    #   name=serializers.SerializerMethodField(read_only=True)
    #   image=serializers.SerializerMethodField(read_only=True)
    #   price=serializers.SerializerMethodField(read_only=True)
    #   countInStock=serializers.SerializerMethodField(read_only=True)
    #   isAdmin=serializers.SerializerMethodField(read_only=True)
    #   token=serializers.SerializerMethodField(read_only=True)
      
      
    class Meta:
        model=OrderItem
        fields = '__all__'
        
        # fields= ['_id',
        #          'name',
        #          'image',
        #          'price',
        #          'countInStock',
                 
        #           ]         
        # def get__id(self, obj):
        #         return obj.__id
            
        # def get_name(self, obj):
        #         return obj._name
            
        # def get_image(self,obj):
        #         return obj._image
            
        # def get_price(self,obj):
        #         return obj._price
            
        # def get_countInStock(self,obj):
        #         return obj._countInStock   
                    
        # def get_isAdmin(self,obj):
        #         return obj.is_staff
            
        #     # def create(self, obj):
        #     #    return obj.token 
              
        # def get_token(self,obj):
        #  token=RefreshToken.for_user(obj)
        #  return str(token.access_token)

        #  refresh = RefreshToken.for_user(user)

        #       return Response({
        #        'access': str(refresh.access_token),
        #        'refresh': str(refresh),
        #     })

class ShippingAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model=ShippingAddress
        fields = '__all__'




class OrderSerializer(serializers.ModelSerializer):
    
    
    
    taxPrice = serializers.DecimalField(max_digits=20,decimal_places=2)  
    shippingPrice = serializers.DecimalField(max_digits=20,decimal_places=2) 
    totalPrice = serializers.DecimalField(max_digits=20,decimal_places=2)
    orderItems = serializers.SerializerMethodField(read_only=True)
    shippingAddress = serializers.SerializerMethodField(read_only=True)
    user = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Order
        fields = '__all__'


    def get_orderItems(self,obj):
        items=obj.orderitem_set.all()
        serializer=OrderItemSerializer(items,many=True)
        return serializer.data
    

    def get_shippingAddress(self,obj):
        try:
            address = ShippingAddressSerializer(
                obj.shippingaddress, many=False).data
        except:
            address = False
        return address

    def get_user(self, obj):
        user = obj.user
        serializer = UserSerializer(user, many=False)
        return serializer.data
