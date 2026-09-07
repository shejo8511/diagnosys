from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, Page
from django.db import IntegrityError, transaction
from datetime import date, datetime
import datetime as dt_datetime
import pytz
from django.contrib.auth.models import User
from company.models import Company
from .models import Patient, PatientExam, ExamSample
from exam.models import TypeExam
from datetime import date, datetime
from django.db.models import Q
from django.http import JsonResponse
from company.selectors import company_for_actor
from exam.services.exams import get_or_create_patient_exam, local_exam_date
from exam.services.samples import create_exam_sample
from .selectors import find_patient_by_identification, patient_exams_for_actor
from .services import calculate_age, get_or_create_patient

# Consulta de Pacientes
def consultPatient(id):
    patient = Patient.objects.get(id=id)
    return patient

# Consulta de Pacientes
def consultTypeExamen(name):
    typeExam = TypeExam.objects.get(name=name)
    return typeExam.id

# Consulta de Compania
def consultCompany(id):
    company = Company.objects.get(id=id)
    return company

# Consulta de Tipo Examen
def consultTypeExam(id):
    #TypeExam(objTypeExam) 
    objTypeExam = TypeExam.objects.get(id=id)
    return objTypeExam

# Consulta de Tipo Examen
def consultTypeExamName(name):
    type_exam_id = TypeExam.objects.get(name=name)
    return type_exam_id.id

# Consulta de Tipo Examen
def consultTypeExamId(id):
    objTypeExam = TypeExam.objects.get(id=id)
    return objTypeExam

# Consulta de Tipo Examen OBJETO
def consultTypeExamObj(name):
    objTypeExam = TypeExam.objects.filter(name=name).values()
    return objTypeExam

# Consulta de Paciente OBJETO
def consultPatientObj(name):
    objPatient = Patient.objects.filter(name=name).values()
    return objPatient

# Consulta de Paciente Examen
def consultPatientExam(id):
    patientExam = PatientExam.objects.get(id=id)
    return patientExam

# Consulta de User
def consultUser(id):
    user = User.objects.get(id=id)
    return user

# Fecha de Ahora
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

# Fecha y Tiempo de Ahora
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

# Calcual la Edad recibiendo la fecha cumpleaños
def calatorAge(birthday_str):
    """Compatibility shim for the historical import used by tests/callers."""
    return calculate_age(birthday_str)

#Listado de Pacientes
@login_required
def listPatientExam(request):
    company = company_for_actor(request.user)
    search_term = request.GET.get('search_term')
    if company or request.user.is_superuser:
        listPatientExam = patient_exams_for_actor(request.user, search_term)
        paginator = Paginator(listPatientExam, 10)  # Especifica el número de elementos por página
        page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
        page = paginator.get_page(page_number)  # Obtiene la página solicitada
        context = {'listPatientExam':listPatientExam,'company':company,'page':page}
        return render(request,'list_patient.html',context)

#Crear Paciente
def createPatient(identification,full_name,company,birthday,user):
    """Compatibility shim around the Patient application service."""
    actor = User.objects.get(pk=user)
    return get_or_create_patient(
        actor=actor,
        company_id=company,
        identification=identification,
        full_name=full_name,
        birthday=birthday,
    ).pk

#Crear Examen Paciente
def createPatientExam(patient,type_exam,company,user):
    """Compatibility shim around the Exam application service."""
    actor = User.objects.get(pk=user)
    return get_or_create_patient_exam(
        actor=actor,
        patient_id=patient,
        type_exam_id=type_exam,
        company_id=company,
    ).pk

def savePatientImg(name,patient,typeExam,patientExam,company,url_folder_sample,sample_url,user):
    """Compatibility shim around the coherent ExamSample service."""
    try:
        actor = User.objects.get(pk=user)
        return create_exam_sample(
            actor=actor,
            exam_id=patientExam,
            name=name,
            url_folder_sample=url_folder_sample,
            sample_url=sample_url,
            save_date=local_exam_date(),
            expected_patient_id=patient,
            expected_type_exam_id=typeExam,
            expected_company_id=company,
        ).pk
    except Exception:
        return None

@login_required
def search_patient_ajax(request):
    # Obtenemos la identificación que envía el JavaScript
    identification = request.GET.get('identification', None)

    if identification:
        # Buscamos el paciente por identificación y compañía
        patient = find_patient_by_identification(request.user, identification)

        if patient:
            # Si existe, devolvemos los datos empaquetados en JSON
            return JsonResponse({
                'success': True,
                'full_name': patient.full_name,
                # Formateamos la fecha a YYYY-MM-DD para que el input type="date" lo entienda
                'birthday': patient.birthday.strftime('%Y-%m-%d') if patient.birthday else ''
            })

    # Si no hay identificación, no hay compañía, o no existe el paciente
    return JsonResponse({'success': False})
