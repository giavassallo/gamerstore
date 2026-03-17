from django.shortcuts import redirect


# redirection in application for vendor only
def vendor_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user_type != 'vendor':
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


# redirection in application for buyer only
def buyer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user_type != 'buyer':
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper