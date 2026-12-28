from django import forms
from deals.models import Deal


class DealForm(forms.ModelForm):


    class Meta:
        model = Deal
        fields = ("customer", "manager", "title", "amount")


    def clean_amount(self):
        amount = self.cleaned_data.get("amount")

        if amount <= 0:
            raise forms.ValidationError("Сумма сделки должна быть больше нуля.")
        
        return amount


class DealStageForm(forms.Form):
    stage = forms.ChoiceField(
        label="Стадия сделки",
        choices=Deal.Stage.choices,
    )