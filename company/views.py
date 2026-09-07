import json
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.http import Http404, JsonResponse
from django.conf import settings
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator, Page
from .models import Company, Membership, Country, Province, City
from .forms import CompanyForm, MembershipForm, CountryForm, ProvinceForm, CityForm
from user.forms import CustomUserChangeForm,CustomUserEditForm,PasswordChangeForm
from .selectors import (
    company_for_actor,
    company_location_options,
    get_company_for_actor,
    get_manageable_user,
    manageable_companies,
)
from .services import (
    COMPANY_EDIT_FIELDS,
    USER_EDIT_FIELDS,
    change_managed_user_password,
    update_company_account,
)
from security_audit.catalog import RateScope
from security_audit.rate_limits import (
    consume_request_limit,
    legacy_rate_limited_response,
)

SAFE_ERROR_MESSAGE = 'Ocurrió un error al procesar la solicitud.'

# Create your views here.
@login_required
def membership(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        if request.method == 'POST':
            #POST
            membership_form = MembershipForm(request.POST)
            if membership_form.is_valid():
                membership_form.save()
                return redirect('company:list_membership')
            else:
                if membership_form.errors:
                    message_errMemb = membership_form.errors.as_text()
                    return render(request,'membership/membership.html',{'message':message_errMemb,'membership_form':membership_form,'company':company_user})
        else:
            #GET
            membership_form = MembershipForm()
            return render(request,'membership/membership.html',{'company': company_user,'membership_form':membership_form})
    except Exception:
        return render(request, 'membership/membership.html', {'message': SAFE_ERROR_MESSAGE,'membership_form': membership_form,'company':company_user})

@login_required
def listMembership(request):
    company = Company.objects.filter(user_id=request.user.id).first()
    if company:
        list_membership = Membership.objects.filter(enabled=1).order_by('cost')
        paginator = Paginator(list_membership, 10)  # Especifica el número de elementos por página
        page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
        page = paginator.get_page(page_number)  # Obtiene la página solicitada
        context = {
            'list_membership':list_membership,
            'company':company,
            'page':page,
            }
        return render(request,'membership/list_membership.html', context)

@login_required
def country(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        if request.method == 'POST':
            country_form = CountryForm(request.POST)
            if country_form.is_valid():
                country_form.save()
                return redirect('/company/location/country/list_country/',{'company': company_user})
            else:
                if country_form.errors:
                    message_errMemb = country_form.errors.as_text()
                    return render(request,'location/country/country.html',{'message':message_errMemb,'country_form':country_form,'company':company_user})
        if request.method == 'GET':
            country_form = CountryForm()
            return render(request,'location/country/country.html',{'company': company_user,'country_form':country_form})
            
    except Exception:
        return render(request, 'location/country/country.html', {'message': SAFE_ERROR_MESSAGE,'country_form': country_form,'company':company_user})
        
@login_required
def listCountry(request):
    company = Company.objects.filter(user_id=request.user.id).first()
    if company:
        list_country = Country.objects.filter(enabled=1).order_by('name')
        paginator = Paginator(list_country, 5)  # Especifica el número de elementos por página
        page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
        page = paginator.get_page(page_number)  # Obtiene la página solicitada
        context = {
            #'list_country':list_country,
            'page_objects': page.object_list,
            'company':company,
            'page':page,
            }
        return render(request,'location/country/list_country.html', context)

@login_required
def province(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        country_list = Country.objects.filter(enabled=1)
        if request.method == 'POST':
            province_form = ProvinceForm(request.POST)
            if province_form.is_valid():
                province = province_form.save(commit=False)  # Evita guardar de inmediato
                province.country = province_form.cleaned_data['country']  # Asigna el país seleccionado
                province_form.save()
                return redirect('/company/location/province/list_province/',{'company': company_user, 'country_list': country_list,})
            else:
                if province_form.errors:
                    message_errMemb = province_form.errors.as_text()
                    return render(request,'location/province/province.html',{'message':message_errMemb,'province_form':province_form,'company':company_user,'country_list': country_list,})
        if request.method == 'GET':
            province_form = ProvinceForm()
            return render(request,'location/province/province.html',{'company': company_user,'province_form':province_form,'country_list': country_list,})
            
    except Exception:
        return render(request, 'location/province/province.html', {'message': SAFE_ERROR_MESSAGE,'province_form': province_form,'company':company_user,'country_list': country_list,})

@login_required
def listProvince(request):
    company = Company.objects.filter(user_id=request.user.id).first()
    if company:
        list_province = Province.objects.filter(enabled=1).order_by('name')
        paginator = Paginator(list_province, 5)  # Especifica el número de elementos por página
        page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
        page = paginator.get_page(page_number)  # Obtiene la página solicitada
        context = {
            'page_objects': page.object_list,
            'company':company,
            'page':page,
            }
        return render(request,'location/province/list_province.html', context)

def ajax_provinces_city(request,country_id):
    listProvince = Province.objects.filter(country=country_id).order_by('name')
    resListProvince = list(listProvince.values('id', 'name'))
    return JsonResponse({
        'province' : resListProvince,
    })

def ajax_provinces(request, country_id):
    provinces = Province.objects.filter(country_id=country_id, enabled=1).order_by('name')
    # Devolvemos una lista de diccionarios, que es lo que JavaScript espera.
    return JsonResponse(list(provinces.values('id', 'name')), safe=False)

def ajax_citys(request, province_id):
    cities = City.objects.filter(province_id=province_id, enabled=1).order_by('name')
    return JsonResponse(list(cities.values('id', 'name')), safe=False)

@login_required
def city(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        country_list = Country.objects.filter(enabled=1)
        province_list = Province.objects.filter(enabled=1)
        if request.method == 'POST':
            city_form = CityForm(request.POST)
            if city_form.is_valid():
                city = city_form.save(commit=False)  # Evita guardar de inmediato
                city.country = city_form.cleaned_data['country']  # Asigna el país seleccionado
                city.province = city_form.cleaned_data['province']  # Asigna el province seleccionado
                city_form.save()
                return redirect('/company/location/city/list_city/',{'company': company_user, 'country_list': country_list,})
            else:
                if city_form.errors:
                    message_errMemb = city_form.errors.as_text()
                    return render(request,'location/city/city.html',{'message':message_errMemb,'city_form':city_form,'company':company_user,'country_list': country_list,})
        if request.method == 'GET':
            city_form = ProvinceForm()
            return render(request,'location/city/city.html',{'company': company_user,'city_form':city_form,'country_list': country_list,})
            
    except Exception:
        return render(request, 'location/city/city.html', {'message': SAFE_ERROR_MESSAGE,'city_form': city_form,'company':company_user,'country_list': country_list,})

@login_required
def listCity(request):
    company = Company.objects.filter(user_id=request.user.id).first()
    if company:
        list_city = City.objects.filter(enabled=1).order_by('name')
        paginator = Paginator(list_city, 5)  # Especifica el número de elementos por página
        page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
        page = paginator.get_page(page_number)  # Obtiene la página solicitada
        context = {
            'page_objects': page.object_list,
            'company':company,
            'page':page,
            }
        return render(request,'location/city/list_city.html', context)

#Listado de Usuarios
@login_required
def listUsers(request):
    if not request.user.is_superuser:
        raise Http404

    company = company_for_actor(request.user)
    search_term = request.GET.get('search_term')
    listUsuarios = manageable_companies(request.user, search_term)
    paginator = Paginator(listUsuarios, 10)
    page = paginator.get_page(request.GET.get('page'))
    context = {
        'listUsuarios': listUsuarios,
        'company': company,
        'page': page,
    }
    return render(request, 'listUsers.html', context)

@login_required
def company_edit(request, company_id):
    try:
        company = get_company_for_actor(request.user, company_id)
    except Company.DoesNotExist as exc:
        raise Http404 from exc
    user = company.user

    if request.method == 'POST':
        # Al guardar, pasamos 'instance' para que Django actualice el objeto existente
        company_form = CompanyForm(request.POST, request.FILES, instance=company)
        # Usamos el formulario de edición de usuario SIN contraseña
        user_form = CustomUserEditForm(request.POST, instance=user)

        if company_form.is_valid() and user_form.is_valid():
            update_company_account(
                actor=request.user,
                company_id=company.pk,
                company_data={
                    field: company_form.cleaned_data[field]
                    for field in COMPANY_EDIT_FIELDS
                },
                user_data={
                    field: user_form.cleaned_data[field]
                    for field in USER_EDIT_FIELDS
                },
            )
            return redirect('company:listUsers') # O a donde quieras ir después de editar
    else:
        # Al cargar la página (GET), inicializamos los formularios con los datos existentes
        company_form = CompanyForm(instance=company)
        user_form = CustomUserEditForm(instance=user)

    # --- LÓGICA CLAVE PARA POBLAR LOS SELECTS ---
    # Obtenemos las listas de opciones para los menús desplegables.
    # Estas listas se basan en los datos que la compañía ya tiene guardados.
    location_options = company_location_options(company)

    # 3. Preparamos el contexto completo para el template
    context = {
        'company': company,
        'company_form': company_form,
        'user_form': user_form,
        
        # Estas son las listas completas de opciones para los menús
        'country_list': location_options['countries'],
        'provinces_for_country': location_options['provinces'],
        'cities_for_province': location_options['cities'],
    }
    
    return render(request, 'company_edit.html', context)

@login_required
@require_POST # Esta vista solo debe aceptar peticiones POST
def change_user_password(request, user_id):
    rate_decision = consume_request_limit(
        request, RateScope.PASSWORD_CHANGE, f"target:{user_id}"
    )
    if not rate_decision.allowed:
        return legacy_rate_limited_response(rate_decision)
    try:
        user_to_change = get_manageable_user(request.user, user_id)
    except get_user_model().DoesNotExist as exc:
        raise Http404 from exc
    
    # Creamos una instancia del formulario con los datos enviados (request.POST)
    form = PasswordChangeForm(request.POST)

    # Validamos el formulario
    if form.is_valid():
        new_password = form.cleaned_data['password']
        # Usamos set_password() para guardar la contraseña de forma segura (encriptada)
        user_to_change = change_managed_user_password(
            actor=request.user,
            target_user_id=user_to_change.pk,
            new_password=new_password,
        )
        
        # Añadimos un mensaje de éxito para mostrarlo en la siguiente página
        messages.success(request, f'La contraseña del usuario {user_to_change.username} ha sido cambiada exitosamente.')
    else:
        # Si el formulario no es válido (ej. las contraseñas no coinciden), mostramos un error
        # Se puede mejorar para pasar los errores del form al template
        messages.error(request, 'Error al cambiar la contraseña: Las contraseñas no coinciden.')

    # Redirigimos de vuelta a la lista de usuarios
    return redirect('company:listUsers')
