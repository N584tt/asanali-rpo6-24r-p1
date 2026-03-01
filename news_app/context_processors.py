from .models import Category, Add

def categories_processor(request):
    categories = Category.objects.all()
    adds = Add.objects.all()
    return {'categories': categories, 'adds': adds}