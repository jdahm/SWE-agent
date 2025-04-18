from django import forms
import warnings
from django.conf import settings

# Configure Django settings
settings.configure(USE_I18N=False)

# Enable warnings to be displayed
warnings.filterwarnings("always")

class ColorPicker(forms.Widget):
    class Media:
        js = ["color-picker.js"]

class SimpleTextWidget(forms.Widget):
    class Media:
        js = ["text-editor.js"]

class FancyTextWidget(forms.Widget):
    class Media:
        js = ["text-editor.js", "text-editor-extras.js", "color-picker.js"]

class MyForm(forms.Form):
    background_color = forms.CharField(widget=ColorPicker())
    intro = forms.CharField(widget=SimpleTextWidget())
    body = forms.CharField(widget=FancyTextWidget())

# Print the media for each widget
print("ColorPicker().media:", ColorPicker().media._js)
print("SimpleTextWidget().media:", SimpleTextWidget().media._js)
print("FancyTextWidget().media:", FancyTextWidget().media._js)

# Print the combined media
form = MyForm()
print("MyForm().media:", form.media._js)