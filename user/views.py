from django.http import JsonResponse
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import user_passes_test, login_required
from django.views.decorators.http import require_POST
from django.contrib.auth.models import User
from .forms import LoginForm
from company.forms import CompanyForm
from user.forms import CustomUserCreationForm
from company.models import Company, Membership, Country, Province, City
from exam.models import TypeExam
from django.contrib.auth import login, logout, authenticate
#Rest Framework
from rest_framework.decorators import api_view, parser_classes, permission_classes
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
#Para Fechas (dateTimeNowEcuador,dateNowEcuador)
from datetime import date, datetime
import datetime as dt_datetime
import pytz

from company.services import COMPANY_EDIT_FIELDS, register_company_account
from security_audit.catalog import (
    AuditEventType,
    AuditOutcome,
    AuditResourceType,
    RateScope,
)
from security_audit.rate_limits import (
    consume_request_limit,
    enforce_api_rate_limit,
    legacy_rate_limited_response,
)
from security_audit.services import record_event, record_event_best_effort

SAFE_ERROR_MESSAGE = 'Ocurrió un error al procesar la solicitud.'

#Funciones Fechas
def dateTimeNowEcuador():
    ## Hora Ajustada
    # Obtener el tiempo actual con la zona horaria UTC
    now_utc = dt_datetime.datetime.now(tz=pytz.utc)

    # Convertir a la zona horaria deseada
    timezone = pytz.timezone('America/Guayaquil')  # Cambia 'America/New_York' a la zona horaria deseada
    now_local = now_utc.astimezone(timezone)

    # Restar 5 horas al tiempo local
    adjusted_time = now_local - dt_datetime.timedelta()

    # Formatear la hora ajustada como una cadena
    adjusted_time_str = adjusted_time.strftime('%Y'+'-'+'%m'+'-'+'%d-%H'+':'+'%M'+':'+'%S')

    return adjusted_time_str

def dateNowEcuador():
    # Hora Ajustada
    # Obtener el tiempo actual con la zona horaria UTC
    now_utc = datetime.now(tz=pytz.utc)

    # Convertir a la zona horaria deseada
    timezone = pytz.timezone('America/Guayaquil')  # Cambia 'America/New_York' a la zona horaria deseada
    now_local = now_utc.astimezone(timezone)

    # Restar 5 horas al tiempo local
    adjusted_date = now_local - dt_datetime.timedelta()

    # Formatear la hora ajustada como una cadena
    adjusted_date_str = adjusted_date.strftime('%Y'+'-'+'%m'+'-'+'%d')

    return adjusted_date_str

# Para Cerrar Sesion
@login_required
@require_POST
def singout (request):
    actor = request.user
    record_event_best_effort(
        event_type=AuditEventType.AUTH_LOGOUT,
        actor=actor,
        resource_type=AuditResourceType.USER,
        resource_id=actor.pk,
    )
    logout(request)
    return redirect('signin')

def unauthenticated_user(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home')
        else:
            return view_func(request, *args, **kwargs)
    return wrapper_func

#Para iniciar la Sesion
@unauthenticated_user
def signin (request):
    if request.method == 'POST':
        normalized_username = str(request.POST.get('username', '')).strip().casefold()
        rate_decision = consume_request_limit(
            request,
            RateScope.AUTH_LOGIN,
            f"credential:{normalized_username}",
            include_network=True,
        )
        if not rate_decision.allowed:
            return legacy_rate_limited_response(rate_decision)
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(request,username=form.cleaned_data['username'],password=form.cleaned_data['password'])
            if user is not None:
                record_event(
                    event_type=AuditEventType.AUTH_LOGIN_SUCCESS,
                    actor=user,
                    resource_type=AuditResourceType.USER,
                    resource_id=user.pk,
                )
                login(request,user)
                return redirect('home')
            else:
                record_event_best_effort(
                    event_type=AuditEventType.AUTH_LOGIN_FAILURE,
                    actor=None,
                    resource_type=AuditResourceType.USER,
                    resource_id="credential",
                    outcome=AuditOutcome.FAILURE,
                )
                #print("user: "+ str(user))
                form = LoginForm()
                return render(request, 'signin.html',{
                    'form':form,
                    'message':'Usuario o Contraseña incorrectos'
                })
    else:
        if request.method == 'GET':
            #print("GET")
            #if not User.objects.filter(username='administrador',email="administrador@admin.com.ec",is_active=True).exists():
            #    print("No existe User -- Se Crea Usuario Shejo")
            #    user = User(username = 'administrador',
            #                is_superuser = True,
            #                first_name = 'Administrador',
            #                last_name = 'Admin',
            #                email = 'administrador@admin.com.ec',
            #                is_active = True)
            #    user.set_password('123Stream..')
            #    user.save()
            #    company = Company(company_name='Aministrador',
            #                    name='Admin',
            #                    last_name='Admin',
            #                    identification='1234567890',
            #                    identification_type='CI',
            #                    phone='099999999',
            #                    address='------------',
            #                    registration_date=dateNowEcuador(),
            #                    pay_date=dateNowEcuador(),
            #                    date_creation=dateTimeNowEcuador,
            #                    enabled_comp=1,
            #                    user_id=user.id)
            #    company.save()
            #else:
            #    print("Existe User: "+str(User.objects.filter(username='administrador',email="administrador@admin.com.ec",is_active=True).exists()))
            form = LoginForm()
            return render(request, 'signin.html',{
                'form':form
            })

#Para ir al Inicio de la aplicacion
@login_required
def home (request):
    company = Company.objects.filter(user_id=request.user.id).first()
    type_exams = TypeExam.objects.filter(enabled=1)
    type_exams_list = list(type_exams.values('id', 'name'))
    try:
        if request.method == 'GET':
            context = {
                'company': company,
                'typeExam': type_exams_list,
            }
            return render(request, 'home.html',context)
        else:
            return render(request, 'home.html',context)
    except Exception:
        return render(request, 'home.html', {'message': SAFE_ERROR_MESSAGE, 'company': company})

def ajax_provinces_city(request,country_id):
    listProvince = Province.objects.filter(country=country_id).order_by('name')
    resListProvince = list(listProvince.values('id', 'name'))
    return JsonResponse({
        'province' : resListProvince,
    })

def ajax_provinces(request,country_id):
    listProvince = Province.objects.filter(country=country_id).order_by('name')
    resListProvince = list(listProvince.values('id', 'name'))
    return JsonResponse({
        'province' : resListProvince,
    })

def ajax_citys(request,province_id):
    listCity = City.objects.filter(province=province_id).order_by('name')
    resListCity = list(listCity.values('id', 'name'))
    return JsonResponse({
        'city' : resListCity,
    })

@login_required
#@user_passes_test(lambda u: u.username == 'administrador', login_url='/home/')
def register(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        memberships = Membership.objects.filter(enabled=1)
        memberships_list = list(memberships.values('id', 'name'))
        country_list = Country.objects.filter(enabled=1)
        if request.method == 'POST':
            user_form = CustomUserCreationForm(request.POST)
            #print("484")
            company_form = CompanyForm(request.POST,request.FILES)
            #print("486")
            password1 = request.POST['password1']
            password2 = request.POST['password2']
            #membershipInt = membership.objects.get(id=1)
            membPOST = request.POST['membership']
            #print("password1: " + password1 + "== password2: " + password2)
            #logo = company_form.logo
            #print("491 logo: " + str(logo))
            if password1 == password2:
                resEmail = User.objects.filter(email=request.POST['email']).first()
                if User.objects.filter(email=request.POST['email']).first():
                    email_errors = 'El Email o Correo Electronico ya existe.'
                    return render(request ,'register.html', {'message':email_errors,'user_form': user_form, 'company_form': company_form,'company':company_user,'memberships_list':memberships_list,'country_list': country_list,})
                resIdentification = Company.objects.filter(identification=request.POST['identification']).first()
                if Company.objects.filter(identification=request.POST['identification']).first():
                    identificarion_errors = 'El Numero de Identificacion ya existe.'
                    return render(request ,'register.html', {'message':identificarion_errors,'user_form': user_form, 'company_form': company_form,'company':company_user,'memberships_list':memberships_list,'country_list': country_list,})
                resUserFormValid = user_form.is_valid()
                resCompFormValid = company_form.is_valid()
                if user_form.is_valid() and company_form.is_valid():
                    #USUARIO
                    #user_form.cleaned_data['is_superuser'] = True
                    user_form.cleaned_data['is_active'] = True
                    user_form.cleaned_data['first_name'] = request.POST['name']
                    user_form.cleaned_data['last_name'] = request.POST['last_name']
                    user_form.cleaned_data['date_join'] = dateTimeNowEcuador()
                    register_company_account(
                        actor=request.user,
                        username=user_form.cleaned_data['username'],
                        email=user_form.cleaned_data['email'],
                        password=user_form.cleaned_data['password1'],
                        first_name=user_form.cleaned_data['first_name'],
                        last_name=user_form.cleaned_data['last_name'],
                        company_data={
                            field: company_form.cleaned_data[field]
                            for field in COMPANY_EDIT_FIELDS
                        },
                        membership_id=membPOST,
                    )
                    return redirect('home')
                else:
                    
                    #if user_form.errors.get('username', None):
                    #    print('LINEA 538')
                    #    username_errors = user_form.errors.get('username', None)
                    #    return render(request ,'register.html', {'message':username_errors,'user_form': user_form, 'company_form': company_form})
                    #if user_form.errors.get('password2'):
                    #    print('LINEA 542')
                    #    password_errors = user_form.errors.get('password2')
                    #    return render(request ,'register.html', {'message':password_errors,'user_form': user_form, 'company_form': company_form})
                    if user_form.errors:
                        message_errUsr = user_form.errors.as_text()
                        #message_err = str(message_errUsr +'  '+ message_errCmp)
                        return render(request ,'register.html', {'message':message_errUsr,'user_form': user_form, 'company_form': company_form,'company':company_user,'memberships_list':memberships_list,'country_list': country_list,})
                    if company_form.errors:
                        message_errCmp = company_form.errors.as_text()
                        return render(request ,'register.html', {'message':message_errCmp,'user_form': user_form, 'company_form': company_form,'company':company_user,'memberships_list':memberships_list,'country_list': country_list,})
            else:
                return render(request ,'register.html', {'message':'Las Contraseñas no conciden','user_form': user_form, 'company_form': company_form,'company':company_user,'memberships_list':memberships_list,'country_list': country_list,})
        else:
            user_form = CustomUserCreationForm()
            company_form = CompanyForm()
            #membership = Membership.objects.filter(enabled=1)#.values_list('id', 'name')
            memberships = Membership.objects.filter(enabled=1)
            memberships_list = list(memberships.values('id', 'name'))
            #print(memberships_list)
        return render(request, 'register.html', {'user_form': user_form, 'company_form': company_form,'company':company_user,'memberships_list':memberships_list,'country_list': country_list,})
    except Exception:
        return render(request, 'register.html', {'message': SAFE_ERROR_MESSAGE,'user_form': user_form, 'company_form': company_form,'company':company_user,'memberships_list':memberships_list,'country_list': country_list,})

@api_view(['POST'])
@permission_classes([AllowAny])
@parser_classes([JSONParser, FormParser, MultiPartParser])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    enforce_api_rate_limit(
        request,
        RateScope.AUTH_LOGIN,
        f"credential:{str(username or '').strip().casefold()}",
        include_network=True,
    )
    #print("linea 709: username: "+ str(username) + " | password: " + str(password))
    user = authenticate(request, username=username, password=password)
    #print("linea 711: user: "+str(user))
    if user is not None:
        record_event(
            event_type=AuditEventType.AUTH_LOGIN_SUCCESS,
            actor=user,
            resource_type=AuditResourceType.USER,
            resource_id=user.pk,
        )
        login(request, user)
        return Response({'message': 'Logged in successfully'},200)
    else:
        record_event_best_effort(
            event_type=AuditEventType.AUTH_LOGIN_FAILURE,
            actor=None,
            resource_type=AuditResourceType.USER,
            resource_id="credential",
            outcome=AuditOutcome.FAILURE,
        )
        return Response({'message': 'Invalid credentials'},400)

def help(request):
    copyri = settings.MEDIA_ROOT + 'copyright.jpg'
    return render(request, 'help.html', {'copyri' : copyri})
