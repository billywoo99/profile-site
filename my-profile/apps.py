from django.apps import AppConfig


class MyProfileConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'my-profile'  # Use the hyphenated directory name
    label = 'my_profile'  # But use a valid Python identifier for the label
