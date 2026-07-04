import os
import sys
import pathlib
import django

# Ensure project root is on sys.path so Django settings package can be imported
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'adopcion_project.settings')
django.setup()

from django.contrib.auth import get_user_model

def create_superuser(username, email, password):
    User = get_user_model()
    qs = User.objects.filter(username=username)
    if qs.exists():
        u = qs.get()
        u.set_password(password)
        u.is_superuser = True
        u.is_staff = True
        u.save()
        print('Superuser existed; password updated')
    else:
        User.objects.create_superuser(username=username, email=email, password=password)
        print('Superuser created')


if __name__ == '__main__':
    create_superuser('enrique', 'enrique@example.com', 'enrique123')
