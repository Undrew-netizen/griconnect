from rest_framework import serializers
from .models import ExpertProfile, FarmerProfile, SupplierProfile,User



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'user_type', 'phone', 'profile_image')

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
      model = User
      fields = ( 'username', 
            'email', 
            'password',
            'user_type',
            'phone',
            'profile_image'
                    )
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            user_type=validated_data['user_type'],
            phone=validated_data['phone'],
            profile_image=validated_data.get('profile_image')
        )

        if user.user_type == "farmer":
           FarmerProfile.objects.create(user=user)

        elif user.user_type =="expert":
           ExpertProfile.objects.create(user=user)

        elif user.user_type == "supplier":
           SupplierProfile.objects.create(user=user)
           
        return user
    
class FarmerProfileSerializers(serializers.ModelSerializer):
       
        user= RegisterSerializer(read_only=True)
        class Meta:
            model = FarmerProfile
            fields = '__all__'
        
class ExpertProfileSerializers(serializers.ModelSerializer):
        user = RegisterSerializer(read_only=True)
        class Meta:
            model = ExpertProfile
            fields = '__all__'

class SuplierProfileSerializers(serializers.ModelSerializer):
        user = RegisterSerializer(read_only=True)
        class Meta:
            model = SupplierProfile
            fields = '__all__'
    