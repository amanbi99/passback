from celery import shared_task
from .models import Applicant, ProxyServer, EmailTask, Config
import logging
from time import sleep
from random import choice
from django.conf import settings
import requests
from django.utils.timezone import localtime, now
from django.db.models import Q
from .utils import RotatingSession
from .vars import headers, site_codes
from .api_script import get_appointment
from django.core.cache import cache

logger = logging.Logger('catch_all')
@shared_task(bind=True, max_retries=1, default_retry_delay=10)
def process_applicant(self, proxy_url=None, backoff_index=1):
    LOCK_EXPIRE = 5  # seconds
    lock_id = "app_lock"
    proxies = {'http': proxy_url, 'https': proxy_url} if proxy_url else {}
    session = RotatingSession(proxies=proxies, headers=choice(headers), timeout=20)

    data_1 = None
    try:
        response = session.get("https://ethiopianpassportapi.ethiopianairlines.com/Master/api/V1.0/AdvancedRestriction/GetAll")

        #Decode and print response
        if response.ok:
            data_1 = response.json()
            print("✅ get all")
            #print("✅ response1:", data_1)
        else:
            print(f"❌ get all: {response.status_code}")
            raise Exception(f"request 2 faild with status code: {response.status_code} and response text: {response.text}")
    except Exception as e:
        logger.error(f"get all proxy {proxy_url}")
        logger.error(e, exc_info=True)
        raise self.retry(exc=e)


    applicant_id_list = Applicant.objects.filter(status='pending').order_by('-atemptes').values_list('id', flat=True)
    if not applicant_id_list:
        return

    if data_1:
        
        for applicant_id in applicant_id_list:
            applicant = None
            for _ in range(10):
                acquire_lock = cache.add(lock_id, 1, LOCK_EXPIRE)
                if acquire_lock:
                    applicant = Applicant.objects.get(id=applicant_id)
                    break
                else:
                    print("blocked by lock, retrying")
                    sleep(choice((1, 2)))

            if not applicant:
                continue
            if applicant.status != 'pending':
                logger.warning(f"Applicant {applicant_id} handled, skipping.")
                cache.delete(lock_id)
                continue
            applicant.status = 'processing'
            applicant.save()
            cache.delete(lock_id)

            try:
                office_param = [r for r in data_1["advancedRestrictions"] if r["officeId"] == site_codes[applicant.site][0]][0]
                result = get_appointment(applicant=applicant, session=session, office_param=office_param, backoff_index=backoff_index)
            
                applicant.status = 'submitted'
                applicant.app_no = result['app_no']
                applicant.order_no = result['order_no']
                applicant.submitted_at = localtime(now())

                email_task, _ = EmailTask.objects.get_or_create(user_email=applicant.user_email)
                email_task.applicant.add(applicant)

            except Exception as e:
                logger.error(f"applicant id {applicant_id} proxy {proxy_url} ")
                logger.error(e, exc_info=True)
                
                if self.request.retries >= self.max_retries:
                    applicant.failed_reason = str(e)
                    applicant.atemptes += 1

                if applicant.atemptes >= 10:
                    applicant.status = 'failed'
                else:
                    applicant.status = 'pending'

                session.new()
                    
            finally:
                saved = None
                for _ in range(10):
                    acquire_lock = cache.add(lock_id, 1, LOCK_EXPIRE)
                    if acquire_lock:
                        applicant.save()
                        cache.delete(lock_id)
                    else:
                        print("blocked by lock, retrying")
                        sleep(choice((1, 2)))

                if not saved: # well i tried lol
                     applicant.save()
                    


    session.close()
    # if execption_count > 0:
    #     # If there was an exception, retry the task
    #     logger.error(f"Retrying tasks for {execption_count} applicants")
    #     raise self.retry(exc=ex)
    raise self.retry()
    
    

# @shared_task
# def dispatch_pending_applications():

    
#     proxy_server_url = [
#         None, # No proxy
#         # "http://196.191.138.230:8001", # my s21 ultra
#         # "http://196.191.131.64:8001", # citynet08
#     ]
#     proxy_server_url.extend([proxy for proxy in ProxyServer.objects.filter(is_active=True).values_list('url', flat=True)])

#     i = 0
#     proxy_multiplier = 2

#     pending_applicants = Applicant.objects.filter(status='pending').order_by('-atemptes').values_list('id', flat=True)
        
#     print(f"Dispatching {len(pending_applicants)} applications to Celery workers.")
#     qouta = -(len(pending_applicants) // -(len(proxy_server_url) * proxy_multiplier)) # Ceiling division to get the number of applications per proxy
#     for x, url in enumerate(proxy_server_url):
#         if x >= pending_applicants.count():
#             break
#         for y in range(proxy_multiplier):
#             process_applicant.delay(pending_applicants[i*qouta:(i*qouta) + qouta], proxy_url=url, backoff_index=y+1)
#             i += 1


@shared_task
def dispatch_pending_applications():

    
    proxy_server_url = [
        None, # No proxy
        # "http://196.191.138.230:8001", # my s21 ultra
        # "http://196.191.131.64:8001", # citynet08
    ]
    proxy_server_url.extend([proxy for proxy in ProxyServer.objects.filter(is_active=True).values_list('url', flat=True)])

    # i = 0
    proxy_multiplier = Config.objects.first().proxy_multiplier

    # pending_applicants = Applicant.objects.filter(status='pending').order_by('-atemptes').values_list('id', flat=True)
        
    print(f"Dispatching applications to Celery workers.")
    # qouta = -(len(pending_applicants) // -(len(proxy_server_url) * proxy_multiplier)) # Ceiling division to get the number of applications per proxy
    for x, url in enumerate(proxy_server_url):
        # if x >= pending_applicants.count():
        #     break
        for y in range(proxy_multiplier):
            # process_applicant.delay(pending_applicants[i*qouta:(i*qouta) + qouta], proxy_url=url, backoff_index=y+1)
            process_applicant.delay(proxy_url=url, backoff_index=y+1)
            sleep(2)
            # i += 1

@shared_task
def probe_site():
    from types import SimpleNamespace

    config = Config.objects.first()
    probe_applicant = {
                "site": config.probe_site,

            }
    probe_applicant = SimpleNamespace(**probe_applicant)
    
    while True:
        try:
            session = RotatingSession(headers=choice(headers), timeout=20)  
            response = session.get("https://ethiopianpassportapi.ethiopianairlines.com/Master/api/V1.0/AdvancedRestriction/GetAll")
            #Decode and print response
            if response.ok:
                data_1 = response.json()
                print("✅ get all")
                #print("✅ response1:", data_1)
            else:
                print(f"❌ get all: {response.status_code}")
                raise Exception(f"request 2 faild with status code: {response.status_code} and response text: {response.text}")
            office_param = [r for r in data_1["advancedRestrictions"] if r["officeId"] == site_codes[probe_applicant.site][0]][0]
            get_appointment(probe_applicant, session=session, office_param=office_param, probe=True)   


            print('Probe successful:')
            check_proxy_servers.delay() # Check the proxy servers after probing the site
            return

        except Exception as e:
            if config.max_probe_time:
                if localtime(now()).time() >= config.max_probe_time:
                    print("❌ max probe time reached, shutting down")
                    return
            print('❌ Probe failed, retrying...')
            #logger.error(e, exc_info=True)
            sleep(config.probe_interval)
    #sleep(10)

    

    


@shared_task
def check_proxy_servers():
    #from requests.exceptions import ProxyError
    for proxy in ProxyServer.objects.all():
        try:
            requests.get('https://api.ipify.org', proxies={'http': proxy.url, 'https': proxy.url}, timeout=5)
            proxy.is_active = True
            print(f"Proxy {proxy.name} is active")
        except Exception as e:
            proxy.is_active = False
            logger.error(f" ❌ Proxy {proxy.name} failed: {e}")
        finally:
            proxy.save()
    
    dispatch_pending_applications.delay() # Dispatch pending applications after checking proxy servers



@shared_task(bind=True, max_retries=30, default_retry_delay=60)
def dispatch_email_tasks(self):
    from django.core.mail import send_mail,get_connection
    from django.template.loader import render_to_string
    from django.utils.html import strip_tags
    ex = None
    execption_count = 0
    PAYMENT_CHOICES = {
        'cbe': 'CBE Mobile Banking',
        'cbe_birr': 'CBE Birr',
        'tele': 'Tele Birr',
    }

    for email_task in EmailTask.objects.all():
        email_applicants = email_task.applicant.all()
        submission_list= []
        for applicant in email_applicants:
            submission_list.append({
            'applicant_name': f"{applicant.first_name} {applicant.middle_name} {applicant.last_name}",
            'order_number': applicant.order_no,
            'payment_method': applicant.get_payment_method_display(),
            'application_numebr': applicant.app_no,
            'submitted_at': localtime(applicant.submitted_at).strftime("%B %d, %Y %I:%M %p")
            })
        
        html_body = render_to_string('submission_email.html', {'submission_count': len(submission_list), 'submission_list': submission_list})
        
        try:
            config = settings.CUSTOM_EMAIL_CONFIG[self.request.retries % 3]  # Use the first config by default
            #config = settings.CUSTOM_EMAIL_CONFIG[0]  # Use the first config by default
            with get_connection(host=config['host'], port=config['port'], username=config['user'], password=config['password'],
                                use_tls= config['use_tls'], use_ssl= config['use_ssl'], fail_silently=False) as connection:

                send_mail(
                    subject="Passport Appointment Submission(s)",
                    message=strip_tags(html_body),
                    html_message=html_body,
                    from_email=config['from'],  # Use the email user as the sender
                    recipient_list=[email_task.user_email],
                    fail_silently=False,
                    connection=connection
                    )
            email_task.delete()
        except Exception as e:
            logger.error(f"Failed to send email to {email_task.user_email}: {e}")
            execption_count += 1
            ex = e
            if self.request.retries >= self.max_retries:
                email_task.delete()
        
        if execption_count > 0:
            # If there was an exception, retry the task
            logger.error(f"Retrying tasks for {execption_count} emails")
            raise self.retry()



def download_document(session, url, file_name):
    from django.core import files
    from django.core.files.base import ContentFile
    """Download applicant's document to a local path."""
    response = session.get(url)
    response.raise_for_status()
    return files.File(ContentFile(response.content), file_name)

@shared_task
def fetch_pending_applicants():
    """Pull pending applicants from front-end Django and save locally."""
    session = RotatingSession(headers=settings.FRONTEND_HEADERS, timeout=20)
    try:
        response = session.get(f"{settings.FRONTEND_BASE_URL}?status=pending")
        response.raise_for_status()
        applicants_data = response.json()
    except Exception as e:
        logger.error(f"Failed to fetch applicants from front-end: {e}")
        session.close()
        raise fetch_pending_applicants.retry(countdown=60, max_retries=30)  # Retry after 60 seconds

    execption_count = 0
    exc= None

    for data in applicants_data:
        try:
            # Download document
            id = download_document( session, f"{settings.FRONTEND_BASE_URL}{data["id"]}/document/?doc_type=id", data["id_card"])
            bc = download_document( session, f"{settings.FRONTEND_BASE_URL}{data["id"]}/document/?doc_type=bc", data["birth_certificate"])

            # Save to local DB
            Applicant.objects.update_or_create(
                front_id=data["id"],
                defaults={
                'first_name': data['first_name'],
                'middle_name' : data['middle_name'],
                'last_name' : data['last_name'],
                'geez_first_name' : data['geez_first_name'],
                'geez_middle_name' : data['geez_middle_name'],
                'geez_last_name' : data['geez_last_name'],
                'birth_date' : data['birth_date'],
                'birth_place' : data['birth_place'],
                'birth_certificate_number' : data['birth_certificate_number'],
                'email' : data['email'], # applicant's email
                'phone_number' : data['phone_number'], # applicant's phone number
                'gender' : data['gender'],
                'marital_status' : data['marital_status'],
                'under_18' : data['under_18'],
                'address_region' : data['address_region'],
                'address_city' : data['address_city'],
                'passport_size' : data['passport_size'], 

                'birth_certificate' : bc,
                'id_card' : id,
                'user_email' : data['user_email'], # account_owner_email -> not efficient to sync full user(account owner) data
                'user_phone_number' : data['user_phone_number'],
                'app_type' : data['app_type'],
                'site' : data['site'],
                
                'payment_method' : data['payment_method'],
                
                'status' : 'pending',
                }
            )

            requests.put(f"{settings.FRONTEND_BASE_URL}{data['id']}/sync/", headers=settings.FRONTEND_HEADERS).raise_for_status()
        except Exception as e:
            execption_count += 1
            exc = e
            logger.error(f"Failed to sync applicant {data['id']} from font-end: {e}")
            session.new()

    print(f"Synced {len(applicants_data) - execption_count} applicants from front-end. {execption_count} faild.")
    session.close()
    if execption_count > 0:
        logger.error(f"Retrying fetch_applicants due to {execption_count} failures.")
        raise fetch_pending_applicants.retry(countdown=60, max_retries=30)  # Retry after 60 seconds


@shared_task
def push_applicants():
    """Push submission results back to front-end Django."""
    submitted = Applicant.objects.filter(Q(status='submitted') | Q(status='failed'), synced_to_front=False)
    execption_count = 0
    exc= None
    session = RotatingSession(headers=settings.FRONTEND_HEADERS, timeout=20)
    for applicant in submitted:
        data = {
            "status": str(applicant.status),
            "app_no": str(applicant.app_no),
            "order_no": str(applicant.order_no),
            "submitted_at": localtime(applicant.submitted_at).strftime("%Y-%m-%d %H:%M:%S"),
        }

        url = f"{settings.FRONTEND_BASE_URL}{applicant.front_id}/submit/"
        try:
            response = session.put(url, json=data)
            response.raise_for_status()
            applicant.synced_to_front = True
            applicant.save()
            print(f"Synced applicant {applicant.front_id} → front-end.")
        except Exception as e:
            execption_count += 1
            exc = e
            session.new()
            print(f"Failed to sync applicant {applicant.front_id}: {e}")
    
    session.close()
    if execption_count > 0:
        logger.error(f"Retrying push_applicants due to {execption_count} failures.")
        raise push_applicants.retry(countdown=60, max_retries=30)  # Retry after 60 seconds