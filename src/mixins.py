from django.utils.http import url_has_allowed_host_and_scheme

class RequestFormAttachMixin:
    """Attach request to form kwargs"""
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs


class NextUrlMixin:
    """Handles `next` redirect URL"""
    default_next = '/'

    def get_next_url(self):
        request = self.request
        redirect_path = request.GET.get('next') or request.POST.get('next')
        if redirect_path and url_has_allowed_host_and_scheme(
            url=redirect_path, allowed_hosts={request.get_host()}
        ):
            return redirect_path
        return self.default_next
