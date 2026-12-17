from django import forms
from django.utils import timezone
from .models import Appointment, ServiceStyle


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            "customer_name", "phone", "email", "service",
            "requested_date", "requested_time", "message"
        ]
        widgets = {
            "requested_date": forms.DateInput(attrs={"type": "date"}),
            "requested_time": forms.TimeInput(attrs={"type": "time"}),
            "message": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].queryset = ServiceStyle.objects.filter(is_active=True)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

    def clean_requested_date(self):
        value = self.cleaned_data["requested_date"]
        if value < timezone.localdate():
            raise forms.ValidationError("Please choose today or a future date.")
        return value
