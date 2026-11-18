import hashlib
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.signals import user_logged_in
from django.contrib.sessions.models import Session
from django.dispatch import receiver
from django.shortcuts import redirect
from .models import ActiveUserSession


def _compute_browser_hash(request):
    ua = (request.META.get("HTTP_USER_AGENT") or "").strip()
    lang = (request.META.get("HTTP_ACCEPT_LANGUAGE") or "").strip()
    raw = f"{ua}|{lang}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


@receiver(user_logged_in)
def enforce_single_session_on_login(sender, request, user, **kwargs):
    if not request.session.session_key:
        request.session.save()
    new_key = request.session.session_key
    b_hash = _compute_browser_hash(request)
    request.session["_browser_hash"] = b_hash

    existing = ActiveUserSession.objects.filter(user=user).first()
    if existing and existing.session_key != new_key:
        Session.objects.filter(session_key=existing.session_key).delete()

    ActiveUserSession.objects.update_or_create(
        user=user,
        defaults={"session_key": new_key, "browser_hash": b_hash},
    )


class SingleBrowserSessionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            cur_key = request.session.session_key
            cur_hash = _compute_browser_hash(request)
            sess_hash = request.session.get("_browser_hash")
            record = ActiveUserSession.objects.filter(user=request.user).first()

            # Terminate session if another browser logged in OR if session/URL was copied to a different browser
            invalid_session = (
                not record
                or record.session_key != cur_key
                or record.browser_hash != cur_hash
                or (sess_hash and sess_hash != cur_hash)
            )
            if invalid_session:
                if cur_key:
                    Session.objects.filter(session_key=cur_key).delete()
                logout(request)
                messages.warning(request, "Your session ended because it was opened in another browser or window. Please sign in again.")
                return redirect("login")

        return self.get_response(request)
