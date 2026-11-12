from django.conf import settings
from django.contrib.auth import REDIRECT_FIELD_NAME
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django_otp import user_has_device
from unfold.sites import UnfoldAdminSite


class SecureAdminSite(UnfoldAdminSite):
    """With ADMIN_REQUIRE_2FA on, the admin opens only for staff who entered a one-time code."""

    def has_permission(self, request):
        allowed = super().has_permission(request)
        if allowed and settings.ADMIN_REQUIRE_2FA:
            return request.user.is_verified()
        return allowed

    def login(self, request, extra_context=None):
        if not settings.ADMIN_REQUIRE_2FA:
            return super().login(request, extra_context)

        user = request.user
        if user.is_authenticated and user.is_active and user.is_staff and not user_has_device(user):
            # Signed in with the password but no authenticator app linked yet: link one first.
            return redirect('two_factor:setup')

        target = request.GET.get(REDIRECT_FIELD_NAME, '')
        if not url_has_allowed_host_and_scheme(target, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
            target = reverse('admin:index')
        return redirect_to_login(target)
