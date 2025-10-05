from django import forms
from .models import Staff, Bus, BusFuel, BusLog, BusRoute, Route, User, BusSubRoute
from django.contrib.auth.forms import UserCreationForm

class StaffForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):

        # Access the staff_instance argument (if provided)
        staff_instance = kwargs.pop('bus_instance', None)

        super(StaffForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
            visible.field.widget.attrs['id'] = 'formGroupExampleInput'

        if staff_instance:
            self.initial['name'] = staff_instance.name
            self.initial['contact'] = staff_instance.contact
            self.initial['staff_type'] = staff_instance.staff_type
            self.initial['address'] = staff_instance.address
    class Meta:
        model = Staff
        fields = '__all__'



class BusForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        # Access the bus_instance argument (if provided)
        bus_instance = kwargs.pop('bus_instance', None)

        super(BusForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
            visible.field.widget.attrs['id'] = 'formGroupExampleInput'
        # Limit choices for driver field to Staff objects with staff_type='Driver'
        self.fields['driver'].queryset = Staff.objects.filter(staff_type='Driver')

        # Limit choices for helper field to Staff objects with staff_type='Helper'
        self.fields['helper'].queryset = Staff.objects.filter(staff_type='Helper')

        #for adding default values

        # Set initial values based on bus_instance attributes (if available)
        if bus_instance:
            self.initial['bus_no'] = bus_instance.bus_no
            self.initial['vehicle_no'] = bus_instance.vehicle_no
            self.initial['driver'] = bus_instance.driver
            self.initial['helper'] = bus_instance.helper
            self.initial['seat_capacity'] = bus_instance.seat_capacity
            self.initial['permit'] = bus_instance.permit
            self.initial['fitness'] = bus_instance.fitness
            self.initial['insurance'] = bus_instance.insurance
            self.initial['road_tax'] = bus_instance.road_tax
            self.initial['pollution'] = bus_instance.pollution
            self.initial['service_due'] = bus_instance.service_due

    class Meta:
        model = Bus
        fields = '__all__'
        widgets = {
            'permit': forms.DateInput(attrs={'type': 'date'}),
            'fitness': forms.DateInput(attrs={'type': 'date'}),
            'insurance': forms.DateInput(attrs={'type': 'date'}),
            'road_tax': forms.DateInput(attrs={'type': 'date'}),
            'pollution': forms.DateInput(attrs={'type': 'date'}),
        }


class BusFuelForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(BusFuelForm, self).__init__(*args, **kwargs)
        self.fields['quantity'].label = "Quantity(in Litre)"
        self.fields['distance'].label = "Distance(in KM)"
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
    class Meta:
        model = BusFuel
        # fields = '__all__'
        exclude = ['is_deleted']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

class BusLogForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(BusLogForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
    class Meta:
        model = BusLog
        fields = '__all__'
        widgets = {
            'entry': forms.DateInput(attrs={'type': 'date'}),
            'exit': forms.DateInput(attrs={'type': 'date'}),
        }

class RouteForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(RouteForm, self).__init__(*args, **kwargs)
        self.fields['parent'].queryset = Route.objects.filter(parent__isnull=True)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
    class Meta:
        model = Route
        fields = '__all__'

class BusRouteForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(BusRouteForm, self).__init__(*args, **kwargs)
        self.fields['route'].queryset = Route.objects.filter(parent__isnull=True)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
    class Meta:
        model = BusRoute
        fields = '__all__'


class BusSubRouteForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(BusSubRouteForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
    class Meta:
        model = BusSubRoute
        fields = '__all__'

class UserForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super(UserForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
    class Meta:
        model = User
        fields = ['name', 'phone', 'username', 'password1', 'password2']
