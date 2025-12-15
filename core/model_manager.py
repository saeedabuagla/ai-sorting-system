import os
import shutil
from django.conf import settings

class ModelManager:
    def __init__(self, models_dir=None):
        if models_dir is None:
            # Default to a 'models' directory in the project root or media
            # Using BASE_DIR from django settings if available, otherwise relative
            try:
                self.models_dir = os.path.join(settings.BASE_DIR, 'models')
            except:
                self.models_dir = 'models'
        else:
            self.models_dir = models_dir

        if not os.path.exists(self.models_dir):
            os.makedirs(self.models_dir)

    def list_models(self):
        """List all .pt files in the models directory."""
        return [f for f in os.listdir(self.models_dir) if f.endswith('.pt')]

    def get_model_path(self, model_name):
        """Get absolute path of a model."""
        return os.path.join(self.models_dir, model_name)

    def save_uploaded_model(self, file_obj, name):
        """Save an uploaded file to the models directory."""
        dest_path = os.path.join(self.models_dir, name)
        with open(dest_path, 'wb+') as destination:
            for chunk in file_obj.chunks():
                destination.write(chunk)
        return dest_path
