import json
from oauth2_provider.oauth2_backends import JSONOAuthLibCore


class HybridOAuthLibCore(JSONOAuthLibCore):
    def extract_body(self, request):
        content_type = request.META.get("CONTENT_TYPE", "")
        if "application/json" in content_type:
            return super().extract_body(request)

        return list(request.POST.items())
