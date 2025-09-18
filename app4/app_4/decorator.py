from django.http import JsonResponse
from .utils import verify_token






def token_required(view_func):
    def wrapped_view(request, *args, **kwargs):
        auth_header = request.META.get('HTTP_AUTHORIZATION', None)
        if not auth_header or not auth_header.startswith('Bearer '):
            return JsonResponse({'error': 'Authorization header missing or invalid'}, status=401)

        token = auth_header.split(" ")[1]
        payload = verify_token(token)
        if not payload:
            return JsonResponse({'error': 'Invalid or expired token'}, status=401)

        
        request.user_name = payload.get('sub')
        return view_func(request, *args, **kwargs)

    return wrapped_view



from .utils import verify_token_via_auth_service

def token_required1(view_func):
    def wrapped_view(request, *args, **kwargs):
        auth_header = request.META.get('HTTP_AUTHORIZATION', None)
        if not auth_header or not auth_header.startswith('Bearer '):
            return JsonResponse({'error': 'Authorization header missing or invalid'}, status=401)

        token = auth_header.split(" ")[1]
        validation_result = verify_token_via_auth_service(token)

        if not validation_result or not validation_result.get("valid"):
            return JsonResponse({'error': 'Invalid or expired token'}, status=401)

        request.user_name = validation_result.get("user")
        return view_func(request, *args, **kwargs)

    return wrapped_view
