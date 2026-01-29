from django.forms.widgets import ClearableFileInput, CheckboxInput

FILE_INPUT_CONTRADICTION = object()

class ClearableMultipleFilesInput(ClearableFileInput):
    allow_multiple_selected = True  # ⚡ Add this line

    def value_from_datadict(self, data, files, name):
        upload = files.getlist(name)  # files.get(name) in Django source

        if not self.is_required and CheckboxInput().value_from_datadict(
                data, files, self.clear_checkbox_name(name)):

            if upload:
                return FILE_INPUT_CONTRADICTION
            return False

        return upload
