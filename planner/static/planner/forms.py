from django import forms
from .models import StudySession, StudyTask


class StudySessionForm(forms.ModelForm):

    hours = forms.IntegerField(
        min_value=0,
        initial=0,
        label="Hours"
    )

    minutes = forms.IntegerField(
        min_value=0,
        max_value=59,
        initial=0,
        label="Minutes"
    )

    class Meta:
        model = StudySession
        fields = [
            'title',
            'subject',
            'scheduled_date',
            'start_time'
        ]

        widgets = {
            'scheduled_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'start_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        hours = cleaned_data.get('hours')
        minutes = cleaned_data.get('minutes')

        if hours is not None and minutes is not None:
            if hours == 0 and minutes == 0:
                raise forms.ValidationError(
                    "Duration must be greater than zero."
                )

        return cleaned_data

    def save(self, commit=True):
        session = super().save(commit=False)

        hours = self.cleaned_data['hours']
        minutes = self.cleaned_data['minutes']

        session.duration = (hours * 60) + minutes

        if commit:
            session.save()

        return session


class StudyTaskForm(forms.ModelForm):

    class Meta:
        model = StudyTask
        fields = ['title', 'description', 'due_date']

        widgets = {
            'due_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }