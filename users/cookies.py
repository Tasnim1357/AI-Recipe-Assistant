from django.conf import settings

ACCESS_COOKIE_MAX_AGE = int(
    settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"].total_seconds()
)

REFRESH_COOKIE_MAX_AGE = int(
    settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds()
)


def set_access_cookie(response, access_token):
    response.set_cookie(
        key="access_token",
        value=str(access_token),
        max_age=ACCESS_COOKIE_MAX_AGE,
        httponly=True,
        secure=settings.AUTH_COOKIE_SECURE,
        samesite=settings.AUTH_COOKIE_SAMESITE,
        path="/",
    )


def set_refresh_cookie(response, refresh_token):
    response.set_cookie(
        key="refresh_token",
        value=str(refresh_token),
        max_age=REFRESH_COOKIE_MAX_AGE,
        httponly=True,
        secure=settings.AUTH_COOKIE_SECURE,
        samesite=settings.AUTH_COOKIE_SAMESITE,
        path="/api/token/",
    )


def set_auth_cookies(response, access_token, refresh_token):
    set_access_cookie(response, access_token)
    set_refresh_cookie(response, refresh_token)


def delete_auth_cookies(response):
    response.delete_cookie(
        key="access_token",
        path="/",
        samesite=settings.AUTH_COOKIE_SAMESITE,
    )

    response.delete_cookie(
        key="refresh_token",
        path="/api/token/",
        samesite=settings.AUTH_COOKIE_SAMESITE,
    )