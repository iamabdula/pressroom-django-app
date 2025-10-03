from django.http import JsonResponse, HttpResponse
from django.contrib.auth.models import User

def get_users(request):
    if not request.user.is_superuser:
        return HttpResponse("Unauthorized", status=401)
    users = User.objects.all()
    data = []
    for user in users:
        data.append({
            "username": user.username,
            "email": user.email,
            "joined": user.date_joined.strftime("%Y-%m-%d"),
            "is_staff": user.is_staff
        })
    return JsonResponse(data, safe=False)


## Please identify bugs or any bad code. Leave a comment below explaining a bit