from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User

class LoginForm(forms.Form):
    username = forms.CharField(max_length=50,widget=forms.TextInput(attrs={'class': 'form-control border-1 shadow-sm px-4 text-primary text-center', 'id': 'username', 'placeholder': 'USUARIO'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control border-1 shadow-sm px-4 text-primary text-center', 'id': 'password', 'placeholder': 'CONTRASEÑA'}), label_suffix='')

class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(max_length="50",widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Username'}))
    email = forms.CharField(max_length="50",widget=forms.TextInput(attrs={'class':'form-control','placeholder':'email@ejemplo.com'}))
    password1 = forms.CharField(max_length="50",widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Contraseña'}))
    password2 = forms.CharField(max_length="50",widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Confirmar Contraseña'}))
    
    class Meta:
        model = User
        fields = ('username','first_name','last_name','email','password1','password2')

class CustomUserChangeForm(UserChangeForm):
    username = forms.CharField(max_length="50",widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Username'}))
    email = forms.CharField(max_length="50",widget=forms.TextInput(attrs={'class':'form-control','placeholder':'email@ejemplo.com'}))
    password1 = forms.CharField(max_length="50",widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Contraseña'}))
    password2 = forms.CharField(max_length="50",widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Confirmar Contraseña'}))
    
    class Meta:
        model = User
        fields = ('username','first_name','last_name','email','password1','password2')

class CustomUserEditForm(forms.ModelForm):
    """
    Este es el formulario especial para editar usuarios existentes.
    No incluye campos de contraseña para mayor seguridad y claridad.
    """
    class Meta:
        model = User # Se basa en el modelo de usuario de Django.
        
        # Define los únicos campos que se podrán editar desde este formulario.
        fields = ('username', 'email', 'first_name', 'last_name')

        # Opcional: añade estilos de Bootstrap a los campos para que se vean bien.
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
        }

class PasswordChangeForm(forms.Form):
    """
    Formulario para que un administrador cambie la contraseña de otro usuario.
    """
    password = forms.CharField(
        label='Nueva Contraseña',
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        required=True
    )
    password_confirmation = forms.CharField(
        label='Confirmar Nueva Contraseña',
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        required=True
    )

    def clean(self):
        """
        Verifica que las dos contraseñas introducidas coincidan.
        """
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirmation = cleaned_data.get("password_confirmation")

        if password and password_confirmation and password != password_confirmation:
            raise forms.ValidationError("Las contraseñas no coinciden.")

        return cleaned_data