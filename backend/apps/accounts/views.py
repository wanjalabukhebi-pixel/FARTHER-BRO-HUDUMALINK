from django.http import JsonResponse


def accounts_home(request):
    return JsonResponse({
        "module": "FARTHER BRO HudumaLink Accounts",
        "features": [
            "Customer accounts",
            "Service provider accounts",
            "User profiles"
        ],
        "status": "Under development"
    })
