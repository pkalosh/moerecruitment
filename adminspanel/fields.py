from django.forms.fields import FileField
from django.core.exceptions import ValidationError
from .widgets import ClearableMultipleFilesInput, FILE_INPUT_CONTRADICTION

class MultipleFilesField(FileField):
    widget = ClearableMultipleFilesInput

    def to_python(self, data):
        """
        Convert input into a list of UploadedFile objects.
        """
        if data is FILE_INPUT_CONTRADICTION:
            raise ValidationError("Contradictory input: cannot upload new files and clear at the same time.")

        if data is False:  # signal to clear files
            if self.required:
                raise ValidationError(self.error_messages['required'], code='required')
            return []

        if not data:
            return []

        if not isinstance(data, list):
            return [data]

        return data

    def validate(self, data):
        """
        Validate each uploaded file individually.
        """
        super().validate(data)  # handles required
        for file in data:
            super().run_validators(file)
