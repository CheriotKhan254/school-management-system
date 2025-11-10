
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

class EmailBackEnd(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):

        print("DEBUG:EmailBackEnd called with",username,password)
        UserModel = get_user_model()

        try:
            user = UserModel.objects.get(email=username)
        except UserModel.DoesNotExist:
            print("DEBUG:User not found with email")
            return None
        else:
            if user.check_password(password):
                print("DEBUG:User authenticated successfully")
                return user
            else:
                print("DEBUG:Password mismatch")
        return None
