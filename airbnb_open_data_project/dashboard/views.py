from django.shortcuts import render


def dashboard_view(request):
    title: "Airbnb Open Data Dashboard"
    avg_price_entire = 350.50
    avg_price_private = 180.20
    total_listing = 1250

    return render(request, 'dashboard/index.html', {
        'avg_price_entire': avg_price_entire,
        'avg_price_private': avg_price_private,
        'total_listing': total_listing,
    })
