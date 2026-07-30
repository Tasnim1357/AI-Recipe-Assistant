from rest_framework.authentication import CSRFCheck
from rest_framework.exceptions import PermissionDenied
from rest_framework_simplejwt.authentication import JWTAuthentication


def dummy_get_response(request):
    return None


class CookieJWTAuthentication(JWTAuthentication):
    def authenticate(self, request):
        # Continue supporting Authorization: Bearer TOKEN for tools such
        # as Postman. Header tokens do not require CSRF protection.
        header = self.get_header(request)

        if header is not None:
            return super().authenticate(request)

        access_token = request.COOKIES.get("access_token")

        if not access_token:
            return None

        validated_token = self.get_validated_token(access_token)
        user = self.get_user(validated_token)

        self.enforce_csrf(request)

        return user, validated_token

    def enforce_csrf(self, request):
        check = CSRFCheck(dummy_get_response)
        check.process_request(request)

        reason = check.process_view(
            request,
            None,
            (),
            {},
        )

        if reason:
            raise PermissionDenied(
                f"CSRF validation failed: {reason}"
            )