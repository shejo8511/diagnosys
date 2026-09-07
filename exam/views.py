import os
from os import path
import pytz
import json
from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.http import Http404, HttpResponse, HttpResponseServerError, FileResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
#from django.contrib.auth.models import User
from django.views.generic import View
from django.core.paginator import Paginator, Page
from django.http import JsonResponse  # Añade esta línea al principio del archivo
#import playsound
#import simpleaudio as sa
from datetime import date, datetime
import datetime as dt_datetime
from .models import TypeExam
from .forms import TypeExamForm
from company.models import Company
from .models import TypeExam
from patient.models import Patient, PatientExam, ExamSample
from company.selectors import company_for_actor
from .reporting import render_pdf_bytes
from .selectors import (
    enabled_exam_types,
    enabled_exams_for_actor,
    exams_for_actor,
    get_exam_for_actor,
    samples_for_exam,
)
from .services.capture import capture_exam_sample
from .services.exams import start_exam_session
from .services.reports import generate_exam_report
from .services.samples import update_exam_report_state
from security_audit.catalog import RateScope
from security_audit.rate_limits import (
    consume_request_limit,
    legacy_rate_limited_response,
)

SAFE_ERROR_MESSAGE = 'Ocurrió un error al procesar la solicitud.'
#from channels.layers import get_channel_layer
#from asgiref.sync import async_to_sync
#PDF
#from reportlab.pdfgen import canvas
#from reportlab.lib.pagesizes import A4,landscape

#Fechas y Horas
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

# Consulta de Tipo Examen ID
def consultTypeExam(id):
    type_exam = TypeExam.objects.get(id=id)
    return type_exam

# Consulta de Tipo Examen ID
def consultTypeExamIdName(id):
    #print("exam/ line 78 id: "+str(id))
    type_exam_name = TypeExam.objects.get(id=id)
    #print("exam/ line 78 type_exam_name: "+type_exam_name.name)
    return type_exam_name.name

# Consulta PatientExam ID
def consultPatientExam(id):
    patientExam = PatientExam.objects.get(id=id)
    return patientExam

# Consulta de Tipo Examen ID
def consultPatientSampleExam(id):
    patientSampleExam = ExamSample.objects.get(id=id)
    return patientSampleExam

# Consulta de Tipo Examen Nombre
def consultTypeExamNameId(name):
    try:
        type_exam = TypeExam.objects.get(name=name)
        return type_exam.id
    except TypeExam.DoesNotExist:
        # No se encontró ningún tipo de examen con ese nombre
        return None

# Consulta de Paciente identification
def consultPatient(identification,company):
    patient = Patient.objects.get(identification=identification,company=company)
    return patient.id

# Consulta de Paciente OBJETO
def consultPatientObj(id):
    objPatient = Patient.objects.filter(id=id).values()
    return objPatient

def consultPatientExam(id):
    objPatientExam = PatientExam.objects.get(id=id)
    return objPatientExam

@login_required
def cancel(request):
    return redirect('home')

@login_required
def listTypeExam(request):
    company = Company.objects.filter(user_id=request.user.id).first()
    if company:
        listTypeExam = enabled_exam_types()
        paginator = Paginator(listTypeExam, 10)  # Especifica el número de elementos por página
        page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
        page = paginator.get_page(page_number)  # Obtiene la página solicitada
        context = {
            'listTypeExam':listTypeExam,
            'company':company,
            'page':page,
            }
        return render(request,'type_exam/list_type_exam.html', context)

@login_required
def listExams(request):
    listExams = enabled_exams_for_actor(request.user)
    paginator = Paginator(listExams, 10)  # Especifica el número de elementos por página
    page_number = request.GET.get('page')  # Obtiene el número de página actual de los parámetros de la URL
    page = paginator.get_page(page_number)  # Obtiene la página solicitada
    context = {
        'page':page,
        }
    return render(request,'stream/listExams.html', context)

@login_required
def detailExams(request, exam_id):
    try:
        exam = get_exam_for_actor(request.user, exam_id)
    except PatientExam.DoesNotExist as exc:
        raise Http404 from exc
    detailExams = exams_for_actor(request.user).filter(id=exam.id).order_by('id')
    detailExamsSample = samples_for_exam(request.user, exam).order_by('id')
    context = {
        'listExams':listExams,
        'company':exam.company,
        'username':exam.company,
        'typeExam':exam.type_exam.name,
        'datailPatient':exam.patient,
        'detailExamsSample':detailExamsSample,
        'exam_reason':exam.exam_reason,
        'additional_procedures':exam.additional_procedures,
        'diagnostic_general':exam.diagnostic_general,
        'results':exam.results,
        'idExam':detailExams,
        }
    return render(request,'stream/detailExams.html', context)


@login_required
@transaction.atomic
def typeExam(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        if request.method == 'POST':
            #POST
            type_exam_form = TypeExamForm(request.POST)
            if type_exam_form.is_valid():
                type_exam_form.save()
                # Recarga la lista de tipos de examen actualizada
                listTypeExam = enabled_exam_types()
                # Actualiza el contexto con la lista nueva
                context = {'company': company_user, 'listTypeExam': listTypeExam}
                #return render(request, 'type_exam/list_type_exam.html',{'company': company_user})
                return render(request, 'type_exam/list_type_exam.html', context)
            else:
                if type_exam_form.errors:
                    message_errMemb = type_exam_form.errors.as_text()
                    return render(request,'type_exam/type_exam.html',{'message':message_errMemb,'type_exam_form':type_exam_form,'company':company_user})
        else:
            #GET
            type_exam_form = TypeExamForm()
        return render(request,'type_exam/type_exam.html',{'company': company_user,'type_exam_form':type_exam_form})
    except Exception:
        return render(request, 'type_exam/type_exam.html', {'message': SAFE_ERROR_MESSAGE,'type_exam_form': type_exam_form,'company':company_user})

@login_required
def type_exam_edit(request, type_exam_id):
    company = Company.objects.filter(user_id=request.user.id).first()
    try:
        type_exam = get_object_or_404(TypeExam, pk=type_exam_id)
        if request.method == 'POST':
            typeExamform = TypeExamForm(request.POST, request.FILES, instance=type_exam)
            if typeExamform.is_valid():
                #type_exam = typeExamform.save(commit=False)
                type_exam.type_exam_url = typeExamform.cleaned_data['type_exam_url']
                
                
                typeExamform.save()
                return redirect('list_type_exam')
        else:
            type_exam_form = TypeExamForm(instance=type_exam)

        context = {'type_exam_form':type_exam_form,'examlogo':type_exam.type_exam_url,'company':company}
        return render(request,'type_exam/type_exam_edit.html',context)

    except Exception:
        context = {'message': SAFE_ERROR_MESSAGE,'type_exam_form':type_exam_form,'examlogo':type_exam.type_exam_url,'company':company}
        return render(request, 'type_exam/list_type_exam.html',context)

@login_required
def guardar_captura(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Método no permitido'}, status=405)

    rate_decision = consume_request_limit(
        request, RateScope.CAPTURE, f"exam:{request.POST.get('idExam', '')}"
    )
    if not rate_decision.allowed:
        return legacy_rate_limited_response(rate_decision, json=True)

    try:
        result = capture_exam_sample(
            actor=request.user,
            exam_id=request.POST.get('idExam'),
            identification=request.POST.get('identification'),
            type_exam_name=request.POST.get('typeExam'),
            encoded_image=request.POST.get('examvideo'),
        )
        return JsonResponse({
            'success': True,
            'imageUrl': result.sample.sample_url.url,
        })
    except (PatientExam.DoesNotExist, PermissionDenied) as exc:
        raise Http404 from exc
    except Exception:
        return JsonResponse({'error': SAFE_ERROR_MESSAGE}, status=500)

@login_required
def videoStream(request):
    company_user = company_for_actor(request.user)
    
    try:
        if request.method == 'POST':
            rate_decision = consume_request_limit(request, RateScope.EXAM_CREATE)
            if not rate_decision.allowed:
                return legacy_rate_limited_response(rate_decision)
            identification = request.POST.get('identification')
            birthday = request.POST.get('birthday')
            full_name = request.POST.get('full_name')
            session = start_exam_session(
                actor=request.user,
                identification=identification,
                full_name=full_name,
                birthday=birthday,
                type_exam_id=request.POST.get('typeExam'),
            )
            context = { 'company':session.company,
                    'identification':identification,
                    'birthday':birthday,
                    'full_name':full_name,
                    'typeExam':session.type_exam.name.upper(),
                    'idExam':session.exam.pk,
                    'username':session.company}
            return render(request, 'stream/videoStream.html',context)
        if request.method == 'GET':
            #print("linea 208: videoStream")
            #type_exams = TypeExam.objects.filter(enabled=1)
            #type_exams_list = list(type_exams.values('id', 'name'))
            #context = {
            #    'company': company_user,
            #    'typeExam': type_exams_list,
            #}
            return redirect("home")
            #return render(request, "home.html", context)
    except Exception:
        #company_user = Company.objects.filter(user_id=request.user.id).first()
        #print("linea 212: videoStream-company_user: "+str(company_user))
        #print("linea 213: videoStream-e: "+str(e))
        return render(request, 'home.html', {'message': SAFE_ERROR_MESSAGE,'company':company_user})

#def createPDF(iduser,idExam):
    #print("line 251 - user: "+ str(iduser))
    #print("line 252 - idExam: "+ str(idExam))
    try:
        #print("linea 269 generate_pdf: "+str(iduser))
        company_user = Company.objects.filter(user_id=iduser).first()
        #-----------------------------
        # Ruta donde se encuentran las imágenes
        ruta_imagenes = ExamSample.objects.filter(patientexam_id=idExam).first()
        examPatient = PatientExam.objects.filter(id=idExam).first()
        patient = Patient.objects.filter(id=examPatient.patient_id).first()
        #print("line 276 - ruta_imagenes.url_folder_sample: " + str(ruta_imagenes.url_folder_sample))
    ##    ruta_imagenes = str(settings.MEDIA_EXAM_USUARIOS_ROOT + request.user.username +'/'+ identification +'_'+ dateNowEcuador())
        ruta_imagenes = str(ruta_imagenes.url_folder_sample)
        #nombre_pdf = str(identification + '_EXAM_'+ dateNowEcuador()+'.pdf')
        #print("line 280 - patient.identification: "+str(patient.identification))
        #print("line 281 - patient: "+str(examPatient.type_exam))
        nombre_pdf = str(patient.identification + '_' + str(examPatient.type_exam) + '_' + dateNowEcuador() + '.pdf')
        #print("linea 283 - nombre del PDF: " + nombre_pdf)
        #print("linea 284 - PDF_SAVE: " + settings.MEDIA_EXAM_PDF)
    ##  ruta_pdf = settings.MEDIA_EXAM_USUARIOS_ROOT +request.user.username+'/'+identification+'_'+dateNowEcuador()+'/'+identification+'_EXAM_'+dateNowEcuador()+".pdf"
        ruta_pdf = settings.MEDIA_EXAM_PDF + request.user.username + '/' + idExam + '_' + patient.identification + '_' +str(examPatient.type_exam) + '_' + dateNowEcuador() + '/' + patient.identification + '_' + str(examPatient.type_exam) + '_' + dateNowEcuador() + '.pdf'
        #print("linea 287 ruta_pdf: "+ str(ruta_pdf))
        #imagenes = [os.path.join(ruta_imagenes, f) for f in os.listdir(ruta_imagenes) if os.path.isfile(os.path.join(ruta_imagenes, f))]
        #print("linea 289 - MEDIA_EXAM_PDF: " + settings.MEDIA_EXAM_PDF)

        #imagenes = [archivo for archivo in os.listdir(settings.EXAMS_SAMPLE_ROOT + username +'/'+ idExam +'_' + patient.identification + '_'+ str(examPatient.type_exam) +'_'+ dateNowEcuador()) if archivo.endswith(".jpg")]
        imagenes = []
        list_img_select = ExamSample.objects.filter(patientexam=idExam,select = 1)
        #print("line 293 - list_img_select: " + str(list_img_select))
        for img in list_img_select:
            objExamPatient = ExamSample.objects.get(id=img.id)
            imagenes.append([objExamPatient.name+'.jpg'])
        #print("imagenes 298: "+str(imagenes))
        #Remover PDF
        if os.path.exists(ruta_pdf):
            os.remove(ruta_pdf)

        # Crear PDF
        pdf = canvas.Canvas(ruta_pdf, pagesize=A4)
        titulo = "Resultado de Examenes"
        pdf.setFont("Courier", 18)
        pdf.drawString(10, 800, titulo)
        w, h = A4
        xlist = [100, 150, 350]
        ylist = [h - 5, h - 120]
        pdf.grid(xlist, ylist)

        # Guardar y cerrar el PDF
        pdf.save()
        return True
        #print("linea 321 : username: "+username)
        #print("linea 322 : idExam: "+idExam)
        #download_pdf(username,idExam)
    except Exception:
        return render(request, 'reports/examsSelect.html', {'message': SAFE_ERROR_MESSAGE,'company':company_user})

@login_required
def streamExam(request):
    company_user = company_for_actor(request.user)
    try:
        if request.method == 'POST':
            rate_decision = consume_request_limit(request, RateScope.EXAM_CREATE)
            if not rate_decision.allowed:
                return legacy_rate_limited_response(rate_decision)
            identification = request.POST.get('identification')
            birthday = request.POST.get('birthday')
            full_name = request.POST.get('full_name')
            session = start_exam_session(
                actor=request.user,
                identification=identification,
                full_name=full_name,
                birthday=birthday,
                type_exam_id=request.POST.get('typeExam'),
            )
            existing_samples = samples_for_exam(
                request.user, session.exam
            ).order_by('-id')
            context = { 'company':session.company,
                    'identification':identification,
                    'birthday':birthday,
                    'full_name':full_name,
                    'typeExam':session.type_exam.name.upper(),
                    'idExam':session.exam.pk,
                    'username':session.company,
                    'existing_samples': existing_samples
                    }
            return render(request, 'stream/streamExam.html',context)
        if request.method == 'GET':
            #type_exams = TypeExam.objects.filter(enabled=1)
            #type_exams_list = list(type_exams.values('id', 'name'))
            #context = {
            #    'company': company_user,
            #    'typeExam': type_exams_list,
            #}
            return redirect("home")
            #return render(request, "home.html", context)
    except Exception:
        #company_user = Company.objects.filter(user_id=request.user.id).first()
        #print("linea 212: videoStream-company_user: "+str(company_user))
        #print("linea 213: videoStream-e: "+str(e))
        return render(request, 'home.html', {'message': SAFE_ERROR_MESSAGE,'company':company_user})
#def createPDF(iduser,idExam):
    #print("line 251 - user: "+ str(iduser))
    #print("line 252 - idExam: "+ str(idExam))
    try:
        #print("linea 269 generate_pdf: "+str(iduser))
        company_user = Company.objects.filter(user_id=iduser).first()
        #-----------------------------
        # Ruta donde se encuentran las imágenes
        ruta_imagenes = ExamSample.objects.filter(patientexam_id=idExam).first()
        examPatient = PatientExam.objects.filter(id=idExam).first()
        patient = Patient.objects.filter(id=examPatient.patient_id).first()
        #print("line 276 - ruta_imagenes.url_folder_sample: " + str(ruta_imagenes.url_folder_sample))
    ##    ruta_imagenes = str(settings.MEDIA_EXAM_USUARIOS_ROOT + request.user.username +'/'+ identification +'_'+ dateNowEcuador())
        ruta_imagenes = str(ruta_imagenes.url_folder_sample)
        #nombre_pdf = str(identification + '_EXAM_'+ dateNowEcuador()+'.pdf')
        #print("line 280 - patient.identification: "+str(patient.identification))
        #print("line 281 - patient: "+str(examPatient.type_exam))
        nombre_pdf = str(patient.identification + '_' + str(examPatient.type_exam) + '_' + dateNowEcuador() + '.pdf')
        #print("linea 283 - nombre del PDF: " + nombre_pdf)
        #print("linea 284 - PDF_SAVE: " + settings.MEDIA_EXAM_PDF)
    ##  ruta_pdf = settings.MEDIA_EXAM_USUARIOS_ROOT +request.user.username+'/'+identification+'_'+dateNowEcuador()+'/'+identification+'_EXAM_'+dateNowEcuador()+".pdf"
        ruta_pdf = settings.MEDIA_EXAM_PDF + request.user.username + '/' + idExam + '_' + patient.identification + '_' +str(examPatient.type_exam) + '_' + dateNowEcuador() + '/' + patient.identification + '_' + str(examPatient.type_exam) + '_' + dateNowEcuador() + '.pdf'
        #print("linea 287 ruta_pdf: "+ str(ruta_pdf))
        #imagenes = [os.path.join(ruta_imagenes, f) for f in os.listdir(ruta_imagenes) if os.path.isfile(os.path.join(ruta_imagenes, f))]
        #print("linea 289 - MEDIA_EXAM_PDF: " + settings.MEDIA_EXAM_PDF)

        #imagenes = [archivo for archivo in os.listdir(settings.EXAMS_SAMPLE_ROOT + username +'/'+ idExam +'_' + patient.identification + '_'+ str(examPatient.type_exam) +'_'+ dateNowEcuador()) if archivo.endswith(".jpg")]
        imagenes = []
        list_img_select = ExamSample.objects.filter(patientexam=idExam,select = 1)
        #print("line 293 - list_img_select: " + str(list_img_select))
        for img in list_img_select:
            objExamPatient = ExamSample.objects.get(id=img.id)
            imagenes.append([objExamPatient.name+'.jpg'])
        #print("imagenes 298: "+str(imagenes))
        #Remover PDF
        if os.path.exists(ruta_pdf):
            os.remove(ruta_pdf)

        # Crear PDF
        pdf = canvas.Canvas(ruta_pdf, pagesize=A4)
        titulo = "Resultado de Examenes"
        pdf.setFont("Courier", 18)
        pdf.drawString(10, 800, titulo)
        w, h = A4
        xlist = [100, 150, 350]
        ylist = [h - 5, h - 120]
        pdf.grid(xlist, ylist)

        # Guardar y cerrar el PDF
        pdf.save()
        return True
        #print("linea 321 : username: "+username)
        #print("linea 322 : idExam: "+idExam)
        #download_pdf(username,idExam)
    except Exception:
        return render(request, 'reports/examsSelect.html', {'message': SAFE_ERROR_MESSAGE,'company':company_user})
    """context = { 'company':company_user,
                        #'identification':objPatient[0]['identification'],
                        #'birthday':birthday,
                        #'full_name':objPatient[0]['full_name'],
                        #'typeExam':consultTypeExam(),
                        #'typeExam':consultTypeExamIdName(objExamPatient[0]['type_exam_id']),
                        #'idExam':idExam,
                        #'listSamplesExam':listSamplesExam,
                        #'diagnostic_general': diagnostic_general,
                        #'exam_reason': exam_reason,
                        #'results': results,
                        #'additional_procedures': additional_procedures,
            }
    return render(request, 'stream/streamExam.html',context)"""

#Renderiza el HTML para Crear el PDF
def render_to_pdf(template_src,iduser, context_dict={}):
    """Compatibility HTTP adapter around the domain PDF byte renderer."""
    Company.objects.get(user_id=iduser)
    content = render_pdf_bytes(template_src, context_dict)
    if content is not None:
        return HttpResponse(content, content_type='application/pdf')
    return None

# Clase para Reporte.
class ReportExam01(View):

    @staticmethod
    def getPDF(iduser,username,idExam):
        actor = get_user_model().objects.get(id=iduser)
        try:
            report = generate_exam_report(
                actor=actor,
                username=username,
                exam_id=idExam,
            )
        except (PatientExam.DoesNotExist, PermissionDenied) as exc:
            raise Http404 from exc
        response = HttpResponse(report.content, content_type='application/pdf')
        response['Content-Disposition'] = (
            'attachment; filename="' + report.filename + '.pdf"'
        )
        return response

    def guardarPDF(request,pdf):
        pass

@login_required
#@transaction.atomic
def examsSelect(request):
    company_user = company_for_actor(request.user)
    
    try:
        # bucle que Redirige hacia el home de la aplicacion
        action = request.GET.get('action')
        if action == 'cancel':
            # Lógica para cancelar
            return redirect('home')  # Redirige al home o realiza otra acción

        # Process the diagnostic text
        idExam = 0
        diagnostic_list = []
        select_list = []
        if request.method == 'POST':
            rate_decision = consume_request_limit(
                request,
                RateScope.REPORT_GENERATION,
                f"exam:{request.POST.get('idExam', '')}",
            )
            if not rate_decision.allowed:
                return legacy_rate_limited_response(rate_decision)
            idExam = request.POST.get('idExam')
            diagnostic_general = request.POST.get('diagnostic_general')
            exam_reason = request.POST.get('exam_reason')
            results = request.POST.get('results')
            additional_procedures = request.POST.get('additional_procedures')
            select_value = request.POST.getlist('select')

            for row in select_value:
                id_object, select = row.split(',')
                select_list.append([id_object, select])

            diagnostic = request.POST.getlist('diagnostic')
            for select_value, diagnostic in zip(select_value, diagnostic):
                id_object, value = select_value.split(',')
                diagnostic_list.append([id_object,diagnostic])

            try:
                update_exam_report_state(
                    actor=request.user,
                    exam_id=idExam,
                    selected_sample_ids=[row[0] for row in select_list],
                    sample_diagnostics={
                        row[0]: row[1] for row in diagnostic_list
                    },
                    diagnostic_general=diagnostic_general,
                    exam_reason=exam_reason,
                    results=results,
                    additional_procedures=additional_procedures,
                )
            except (
                PatientExam.DoesNotExist,
                ExamSample.DoesNotExist,
                PermissionDenied,
            ) as exc:
                raise Http404 from exc
            ReportExam01.getPDF(request.user.id,request.user.username,idExam)
            #print("line 383 - idExam: " + str(idExam))
            #if generate_pdf(request.user.id,request.user.username,idExam):
            #    print("generate_pdf 385 Exams: ")
            #    print("request.user.id 387 Exams: " + str(request.user.id))
            #    print("request.user.username 387 Exams: " + str(request.user.username))
            #    print("idExam 388 idExams: " + str(idExam))
            #    response = pdf_download(request.user.id,request.user.username,idExam)
            context = { 'company':company_user,
                        #'identification':objPatient[0]['identification'],
                        #'birthday':birthday,
                        #'full_name':objPatient[0]['full_name'],
                        #'typeExam':consultTypeExam(objExamPatient[0]['type_exam_id']),
                        #'idExam':idExam,
                        #'listSamplesExam':listSamplesExam
            }
            return redirect("home")
        if request.method == 'GET':
            idExam = request.GET.get('idExam')
            try:
                objExam = get_exam_for_actor(request.user, idExam)
            except PatientExam.DoesNotExist as exc:
                raise Http404 from exc
            listSamplesExam = samples_for_exam(request.user, objExam)
            birthday = objExam.patient.birthday.strftime('%Y-%m-%d')
            diagnostic_general = objExam.diagnostic_general
            exam_reason = objExam.exam_reason
            results = objExam.results
            additional_procedures = objExam.additional_procedures
            #Desconexion de Channel
            #usuario = request.user.username
            #channel_layer = get_channel_layer()
            #room_group_name = request.user.username
            #resAsync = async_to_sync(channel_layer.group_send)(room_group_name)
            #print("********resAsync********:"+ str(resAsync))
            context = { 'company':company_user,
                        'identification':objExam.patient.identification,
                        'birthday':birthday,
                        'full_name':objExam.patient.full_name,
                        #'typeExam':consultTypeExam(),
                        'typeExam':objExam.type_exam.name,
                        'idExam':idExam,
                        'listSamplesExam':listSamplesExam,
                        'diagnostic_general': diagnostic_general,
                        'exam_reason': exam_reason,
                        'results': results,
                        'additional_procedures': additional_procedures,
            }
            return render(request,'reports/examsSelect.html',context)
    except Http404:
        raise
    except Exception:
        return render(request, 'reports/examsSelect.html', {'message': SAFE_ERROR_MESSAGE,'company':company_user})

@login_required
def saveExams(request,idExam):
    company_user = Company.objects.filter(user_id=request.user.id).first()
    try:
        if request.method == 'POST':
            return redirect("home")
        if request.method == 'GET':
            return redirect("home")
    except Exception:
        return render(request, 'reports/examsSelect.html', {'message': SAFE_ERROR_MESSAGE,'company':company_user})

@login_required
def guardar_select_diagnostic(request):
    try:
        company_user = Company.objects.filter(user_id=request.user.id).first()
        if request.method == 'POST':
            # Obtiene los datos del Paciente
            listSamplesExam = json.loads(request.POST.get('listSamplesExam'))
            
            # Devuelve una respuesta de éxito
            return JsonResponse({'success': 'Datos guardados con éxito'}, status=200)
        else:
            # Si se recibe un método de solicitud diferente, envía una respuesta de error
            return JsonResponse({'error': 'Método no permitido'}, status=405)
    except HttpResponseServerError:
        return JsonResponse({'error': SAFE_ERROR_MESSAGE}, status=500)

@login_required
def download_pdf(request):
    identification = str(request.GET.get('identification'))
    #print("identification: " + str(request.GET.get('identification')))
    # Obtener la ruta del archivo PDF
    pdf_path = os.path.join(settings.MEDIA_EXAM_USUARIOS_ROOT + request.user.username + '/' + identification + '_' + dateNowEcuador() , identification + '_EXAM_'+ str(dateNowEcuador()) +'.pdf')
    #print('pdf_path: ',pdf_path)
    filename = (identification +'_EXAM_'+ str(dateNowEcuador()))+'.pdf'
    # Abrir el archivo y leer su contenido
    with open(pdf_path, 'rb') as pdf_file:
        pdf_content = pdf_file.read()

    # Crear una respuesta HTTP con el contenido del PDF
    response = HttpResponse(pdf_content, content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="'+filename+'"'
    return response

@transaction.atomic
def record_diagnostic(request):
    if request.method == 'POST':
        diagnostic = request.POST.get('diagnostic')
        identification = request.POST.get('identification')
        #print("434 - request: "+str(diagnostic))
        #print("434 - request: "+str(identification))
        objePatientExam = PatientExam.objects.get(identification=identification,date_exam=dateNowEcuador())
        if objePatientExam:
            objePatientExam.diagnostic = diagnostic
            objePatientExam.save()
        else:
            return JsonResponse({'success': False,'message':'No se guardo o actualizo el Diagnostico'})
        #return JsonResponse({'success': True,'message':'Se guardo o actualizo el Diagnostico'})
    return JsonResponse({'success': True,'message':'Se guardo o actualizo el Diagnostico'})

@login_required
def abrir_pdf(request, exam_id):
    try:
        exam = get_exam_for_actor(request.user, exam_id)
    except PatientExam.DoesNotExist as exc:
        raise Http404 from exc
    #pdf_url = exam.exam_url
    #exam = get_object_or_404(PatientExam, id=exam_id)
    file_path = str(settings.BASE_DIR) + exam.exam_url  # Obtener la ruta del archivo PDF desde el campo exam_url

    # Realiza alguna validación adicional si es necesario
    return FileResponse(open(file_path, 'rb'), content_type='application/pdf')
    #return redirect(pdf_url)
