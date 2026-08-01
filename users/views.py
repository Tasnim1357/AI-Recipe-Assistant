from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from django.middleware.csrf import get_token
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie

from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView

from .cookies import (
    delete_auth_cookies,
    set_access_cookie,
    set_auth_cookies,
    set_refresh_cookie,
)

from rest_framework.permissions import IsAuthenticated
from .models import NewUser


User = get_user_model()
# # Create your views here.
class CustomUserCreateView(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        reg_serializer = RegisterSerializer(data=request.data)
        if reg_serializer.is_valid():
            reg_serializer.save()
            return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)
        return Response(reg_serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@method_decorator(ensure_csrf_cookie, name="dispatch")
class CSRFTokenView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        return Response({
            "csrfToken": get_token(request),
        })


# @method_decorator(csrf_protect, name="dispatch")
# class CookieTokenObtainPairView(TokenObtainPairView):
#     permission_classes = [AllowAny]
#     authentication_classes = []

#     def post(self, request, *args, **kwargs):
#         response = super().post(request, *args, **kwargs)

#         access_token = response.data.get("access")
#         refresh_token = response.data.get("refresh")

#         if not access_token or not refresh_token:
#             return response

#         token_data = AccessToken(access_token)
#         user = NewUser.objects.get(
#             pk=token_data["user_id"]
#         )

#         set_auth_cookies(
#             response=response,
#             access_token=access_token,
#             refresh_token=refresh_token,
#         )

#         # Do not expose either token to frontend JavaScript.
#         response.data = {
#             "message": "Login successful.",
#             "user": {
#                 "id": user.id,
#                 "email": user.email,
#                 "user_name": user.user_name,
#             },
#         }

#         return response




@method_decorator(csrf_protect, name="dispatch")
class CookieTokenObtainPairView(TokenObtainPairView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)

        access_token = response.data.get("access")
        refresh_token = response.data.get("refresh")

        if not access_token or not refresh_token:
            return response

        try:
            token_data = AccessToken(access_token)
            user = User.objects.get(pk=token_data["user_id"])
        except (TokenError, InvalidToken, User.DoesNotExist, KeyError):
            return Response(
                {"detail": "Unable to identify the authenticated user."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        set_auth_cookies(
            response=response,
            access_token=access_token,
            refresh_token=refresh_token,
        )

        response.data = {
            "message": "Login successful.",
            "user": {
                "id": user.id,
                "email": user.email,
                "user_name": user.user_name,
            },
        }

        return response

@method_decorator(csrf_protect, name="dispatch")
class CookieTokenRefreshView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        refresh_token = request.COOKIES.get(
            "refresh_token"
        )

        if not refresh_token:
            return Response(
                {"detail": "Refresh token is missing."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        serializer = TokenRefreshSerializer(
            data={"refresh": refresh_token}
        )

        try:
            serializer.is_valid(raise_exception=True)
        except (TokenError, InvalidToken):
            return Response(
                {
                    "detail":
                        "Refresh token is invalid or expired."
                },
                status=status.HTTP_401_UNAUTHORIZED,
            )

        tokens = serializer.validated_data

        response = Response({
            "message": "Token refreshed successfully.",
        })

        set_access_cookie(
            response,
            tokens["access"],
        )

        # Returned when ROTATE_REFRESH_TOKENS=True.
        if tokens.get("refresh"):
            set_refresh_cookie(
                response,
                tokens["refresh"],
            )

        return response


@method_decorator(csrf_protect, name="dispatch")
class LogoutView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        refresh_token = request.COOKIES.get(
            "refresh_token"
        )

        if refresh_token:
            try:
                RefreshToken(refresh_token).blacklist()
            except TokenError:
                pass

        response = Response({
            "message": "Logout successful.",
        })

        delete_auth_cookies(response)

        return response


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "id": request.user.id,
            "email": request.user.email,
            "user_name": request.user.user_name,
        })