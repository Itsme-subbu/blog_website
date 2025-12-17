from .models import Category
from about.models import Sociallink

def get_category(request):
    categories= Category.objects.all()
    return dict(categories=categories)


def get_sociallinks(request):
    sociallinks = Sociallink.objects.all()
    return dict(sociallinks=sociallinks)