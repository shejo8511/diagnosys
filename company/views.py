import json
from django.contrib import messages
from django.http import JsonResponse
from django.conf import settings
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator, Page
from .models import Company, Membership, Country, Province, City
from .forms import CompanyForm, MembershipForm, CountryForm, ProvinceForm, CityForm
from user.forms import CustomUserChangeForm,CustomUserEditForm,PasswordChangeForm
from django.db.models import Q

# Create your views here.
@login_required
@csrf_exempt
def membership(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        if request.method == 'POST':
            #POST
            membership_form = MembershipForm(request.POST)
            if membership_form.is_valid():
                membership_form.save()
                return redirect(request, 'membership/list_membership.html',{'company': company_user})
            else:
                if membership_form.errors:
                    message_errMemb = membership_form.errors.as_text()
                    return render(request,'membership/membership.html',{'message':message_errMemb,'membership_form':membership_form,'company':company_user})
        else:
            #GET
            membership_form = MembershipForm()
            print('GET - line30')
            return render(request,'membership/membership.html',{'company': company_user,'membership_form':membership_form})
    except Exception as e:
        print('Exeption: ' + str(e))
        return render(request, 'membership/membership.html', {'message' : e,'membership_form': membership_form,'company':company_user})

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
@csrf_exempt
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
            
    except Exception as e:
        return render(request, 'location/country/country.html', {'message' : e,'country_form': country_form,'company':company_user})
        
@login_required
def listCountry(request):
    company = Company.objects.filter(user_id=request.user.id).first()
    if company:
        list_country = Country.objects.filter(enabled=1).order_by('name')
        print("list_country: "+str(list_country))
        paginator = Paginator(list_country, 5)  # Especifica el número de elementos por página
        page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
        page = paginator.get_page(page_number)  # Obtiene la página solicitada
        print("paginator: "+str(paginator))
        print("page_number: "+str(page_number))
        print("page: "+str(page))
        context = {
            #'list_country':list_country,
            'page_objects': page.object_list,
            'company':company,
            'page':page,
            }
        return render(request,'location/country/list_country.html', context)

@login_required
@csrf_exempt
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
            
    except Exception as e:
        return render(request, 'location/province/province.html', {'message' : e,'province_form': province_form,'company':company_user,'country_list': country_list,})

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
@csrf_exempt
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
            
    except Exception as e:
        return render(request, 'location/city/city.html', {'message' : e,'city_form': city_form,'company':company_user,'country_list': country_list,})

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

def listExams(request):
    pass

#Listado de Usuarios
@login_required
@csrf_exempt
def listUsers(request):
    company = Company.objects.filter(user_id=request.user.id).first()
    if not request.user.is_staff:
        context = {'message': "No tienes permisos para acceder a esta página."}
        return redirect('home')
        #return render(request,'home',context)
    else:
        search_term = request.GET.get('search_term')
        if company:
            if search_term:
                print("----search_term: "+str(search_term))
                #listPatientExam = PatientExam.objects.filter(identification=search_term | full_name=search_term).order_by('-date_exam')
                listUsuarios = Company.objects.filter( 
                    Q(company_name__icontains=search_term) | 
                    Q(identification__icontains=search_term), 
                    enabled=1).order_by('-date_updated')
            else:
                #listPatient = Patient.objects.filter(company_id=company.id)
                listUsuarios = Company.objects.filter(enabled=1).order_by('-date_updated')
            paginator = Paginator(listUsuarios, 10)  # Especifica el número de elementos por página
            page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
            page = paginator.get_page(page_number)  # Obtiene la página solicitada
            context = {'listUsuarios':listUsuarios,'company':company,'page':page}
            return render(request,'listUsers.html',context)

@login_required
def company_edit(request, company_id):
    # Usamos get_object_or_404 para más seguridad y limpieza
    company = get_object_or_404(Company, id=company_id)
    user = company.user

    if request.method == 'POST':
        # Al guardar, pasamos 'instance' para que Django actualice el objeto existente
        company_form = CompanyForm(request.POST, request.FILES, instance=company)
        # Usamos el formulario de edición de usuario SIN contraseña
        user_form = CustomUserEditForm(request.POST, instance=user)

        if company_form.is_valid() and user_form.is_valid():
            company_form.save()
            user_form.save()
            return redirect('company:listUsers') # O a donde quieras ir después de editar
    else:
        # Al cargar la página (GET), inicializamos los formularios con los datos existentes
        company_form = CompanyForm(instance=company)
        user_form = CustomUserEditForm(instance=user)

    # --- LÓGICA CLAVE PARA POBLAR LOS SELECTS ---
    # Obtenemos las listas de opciones para los menús desplegables.
    # Estas listas se basan en los datos que la compañía ya tiene guardados.
    provinces_list = Province.objects.filter(country=company.country, enabled=1)
    cities_list = City.objects.filter(province=company.province, enabled=1)

    # 3. Preparamos el contexto completo para el template
    context = {
        'company': company,
        'company_form': company_form,
        'user_form': user_form,
        
        # Estas son las listas completas de opciones para los menús
        'country_list': Country.objects.filter(enabled=1),
        'provinces_for_country': provinces_list,
        'cities_for_province': cities_list,
    }
    
    return render(request, 'company_edit.html', context)

@login_required
@require_POST # Esta vista solo debe aceptar peticiones POST
def change_user_password(request, user_id):
    # Obtenemos el usuario que se va a modificar
    user_to_change = get_object_or_404(User, id=user_id)
    
    # Creamos una instancia del formulario con los datos enviados (request.POST)
    form = PasswordChangeForm(request.POST)

    # Validamos el formulario
    if form.is_valid():
        new_password = form.cleaned_data['password']
        # Usamos set_password() para guardar la contraseña de forma segura (encriptada)
        user_to_change.set_password(new_password)
        user_to_change.save()
        
        # Añadimos un mensaje de éxito para mostrarlo en la siguiente página
        messages.success(request, f'La contraseña del usuario {user_to_change.username} ha sido cambiada exitosamente.')
    else:
        # Si el formulario no es válido (ej. las contraseñas no coinciden), mostramos un error
        # Se puede mejorar para pasar los errores del form al template
        messages.error(request, 'Error al cambiar la contraseña: Las contraseñas no coinciden.')

    # Redirigimos de vuelta a la lista de usuarios
    return redirect('company:listUsers')