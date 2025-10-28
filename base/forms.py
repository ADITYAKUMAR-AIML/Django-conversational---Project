from django.forms import ModelForm #This is used for creating the model form.
from .models import Room #This is used for importing the room model. 


class RoomForm(ModelForm): #THIS PROVIDES THE "BUILT-IN" Logic.
    class Meta: ##It'll give the multiple configuring options to our model.
        model = Room  #The Room acts as the blueprint here.
        fields = '__all__' ###The fields that we want o include & exclude here.
        exclude = ['host', 'participents']#The fields that we want to exclude.