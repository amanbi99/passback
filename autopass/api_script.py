from datetime import datetime, time, timezone, timedelta
from random import choice
from .vars import marital_code, payment_code, site_codes
from time import sleep

def get_appointment(applicant, session, office_param, probe=False, backoff_index=1):

    try:
    # second request - > send office id and min max days to get appointment date and time with timeslot id.. a lot of data here
        
        today_21 = datetime.combine(datetime.now(timezone.utc).date(), time(21, 0, 0, 0, tzinfo=timezone.utc))
        # Send POST request
        payload = { # -> data from first request
            "startDate": (today_21 + timedelta(days=office_param['minDays'] - 1 )).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
            "endDate": (today_21 + timedelta(days=office_param['maxDays'] - 1 )).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
            "requestTypeId": 2,
            "officeId": site_codes[applicant.site][0],
            "noOfApplicants": 1
        }
        url_2 = "https://ethiopianpassportapi.ethiopianairlines.com/Schedule/api/V1.0/Schedule/GetAvailableDateAndTimes"
        sleep(backoff_index)
        for _ in range(2):
            response = session.post(url_2, json=payload)
            if response.status_code == 429:
                sleep(backoff_index * 4) # disrupt parallel timing by 4 secs incase of rate limiting
            else:
                break
        # Handle response
        if response.ok:
            if probe:
                return
            data_2 = response.json()
            print("✅ Response2:")
            #print(json.dumps(response.json(), indent=2))
        else:
            print(f"❌ Failed 2: {response.status_code} : {response.text}")
            # print(response.text)
            raise Exception(f"request 2 faild with status code: {response.status_code} and response text: {response.text}")

    # end of second request

        chosen_date = choice(data_2["availableDateAndTimes"][:5])
        chosen_time = choice(chosen_date["durations"])
    #3rd request -> send apointment date data and get appointmentResponse id
        payload = { # date and time data from second request
                "id":0,
                "date": chosen_date["date"][:10],
                "durationId": chosen_time["id"],
                "dateTimeFormat":"yyyy-MM-dd",
                "noOfApplicants":1,
                "officeId": site_codes[applicant.site][0],
                "requestTypeId":2
                }
        url_3 = "https://ethiopianpassportapi.ethiopianairlines.com/Schedule/api/V1.0/Schedule/SubmitAppointment"
        sleep(backoff_index)
        for _ in range(2):
            response = session.post(url_3, json=payload)
            if response.status_code == 429:
                sleep(backoff_index * 4) # disrupt parallel timing by 4 secs incase of rate limiting
            else:
                break

        # Handle response
        if response.ok:
            print("✅ Response3:")
            data_3 = response.json()
            #print(json.dumps(response.json(), indent=2))
        else:
            print(f"❌ Failed 3: {response.status_code}")
            print(response.text)
            raise Exception(f"request 3 faild with status code: {response.status_code} and response text: {response.text}")
        
    #end of 3rd request

    #4th request -> send main applicant data and get confirmation also this where we get suffix for app id also id for attachments

        payload = {
            "requestId": 0,
            "requestMode": 0,
            "officeId": site_codes[applicant.site][0], #office id
            "deliverySiteId": site_codes[applicant.site][1], 
            "requestTypeId": 2,
            "appointmentIds": [data_3["appointmentResponses"][0]["id"]], #data from prev request
            "userName": "",
            "deliveryDate": "",
            "status": 0,
            "confirmationNumber": "",
            "applicants": [
                {
                    "personId": 0,
                    "firstName": applicant.first_name.upper(), # from applicant
                    "middleName": applicant.middle_name.upper(), # from applicant
                    "lastName": applicant.last_name.upper(), # from applicant
                    "geezFirstName": applicant.geez_first_name, # from applicant
                    "geezMiddleName": applicant.geez_middle_name, # from applicant
                    "geezLastName": applicant.geez_last_name, # from applicant
                    "dateOfBirth": applicant.birth_date.strftime('%Y-%m-%d'), # from applicant
                    "gender": 1 if applicant.gender == "Male" else 0, # from applicant male = 1, female = 0
                    "nationalityId": 1, # 1 = Eth
                    "height": "",
                    "eyeColor": "",
                    "hairColor": "",
                    "occupationId": None,
                    "birthPlace": applicant.birth_place, # from applicant
                    "birthCertificateId": applicant.birth_certificate_number or "", # from applicant
                    "photoPath": "",
                    "employeeID": "",
                    "applicationNumber": "",
                    "organizationID": "",
                    "isUnder18": applicant.under_18, # from applicant
                    "isAdoption": False,
                    "passportNumber": "",
                    "isDatacorrected": False,
                    "passportPageId": 1, # optional(from applicant) 1=32 pages this wont matter just set to one
                    "correctionType": 0,
                    "maritalStatus": marital_code[applicant.marital_status], #from applicant 0 = single, 1 = married
                    "phoneNumber": applicant.phone_number, #from applicant
                    "email": applicant.email or "", #from applicant
                    "requestReason": 0,
                    "address": {
                        "personId": 0,
                        "addressId": 0,
                        "city": applicant.address_city.upper(), #from applicant
                        "region": applicant.address_region, #from applicant
                        "state": "",
                        "zone": "",
                        "wereda": "",
                        "kebele": "",
                        "street": "",
                        "houseNo": "",
                        "poBox": "",
                        "requestPlace": ""
                    },
                    "familyRequests": []
                }
            ]
        }
        url_4 = "https://ethiopianpassportapi.ethiopianairlines.com/Request/api/V1.0/Request/SubmitRequest"
        sleep(backoff_index)
        for _ in range(2):
            response = session.post(url_4, json=payload)
            if response.status_code == 429:
                sleep(backoff_index * 4) # disrupt parallel timing by 4 secs incase of rate limiting
            else:
                break

        # Handle response
        if response.ok:
            data_4 = response.json()
            print("✅ Response4:")
            #print(json.dumps(response.json(), indent=2))
        else:
            print(f"❌ Failed4: {response.status_code}")
            print(response.text)
            raise Exception(f"request 4 faild with status code: {response.status_code} and response text: {response.text}")

    # end of 4th

    #6 request - > file_attachment uses 4th data
        url_6 = "https://ethiopianpassportapi.ethiopianairlines.com/Request/api/V1.0/RequestAttachments/UploadAttachment"

        data = {
            "personRequestId": data_4["serviceResponseList"][0]["personResponses"]["requestPersonId"],  # Add once for both if server accepts it like that
            # this id is from the 4th request
        }

        with open(applicant.id_card.path, "rb") as id_card, open(applicant.birth_certificate.path, "rb") as bc:
            files = [
                #id file, "10" with binary file upload (9 if under_18 == true)
                ("9" if applicant.under_18 else "10", ("id.jpg", id_card, "image/jpeg")),
                ("11", ("bc.jpg", bc, "image/jpeg")),
            ]
            sleep(backoff_index)
            for _ in range(2):
                response = session.post(url_6, data=data, files=files, timeout=30)
                if response.status_code == 429:
                    sleep(backoff_index * 4) # disrupt parallel timing by 4 secs incase of rate limiting
                else:
                    break 

        # Check the result
        if response.ok:
            print("✅ Upload successful!6")
            #data_6 = response.json()
            #print(response.json())
        else:
            print(f"❌ Upload failed6: {response.status_code}")
            print(response.text)
            raise Exception(f"request 6 faild with status code: {response.status_code} and response text: {response.text}")

    #end of 6

    #final 7 request -> payment request

        payload = { # we get submission data from here
            "FirstName": applicant.first_name.upper(), # from applicant
            "LastName": applicant.last_name.upper(), # from applicant
            "Email": applicant.email or "", # from applicant
            "Phone": "+251" + applicant.phone_number[1:], #from applicant
            "Amount": 5000, #from 5th (just hard code it wont matter)
            "Currency": "ETB",
            "City": applicant.address_city.upper(), #from applicant adress city
            "Country": "ET",
            "Channel": "Mobile",
            "PaymentOptionsId": payment_code[applicant.payment_method], #from applicant 13 = cbe, 9 = cbe_birr, 17 telebirr
            "requestId": data_4["serviceResponseList"][0]["requestId"] # from 4th request
        }
        url_7 = "https://ethiopianpassportapi.ethiopianairlines.com/Payment/api/V1.0/Payment/OrderRequest"
        sleep(backoff_index)
        for _ in range(2): 
            response = session.post(url_7, json=payload, timeout=30)
            if response.ok: # b/c too much of an investiment so far to just ignore
                break
            else:
                sleep(backoff_index * 4)

        # Handle response
        if response.ok:
            print("✅ finished:")
            data_7 = response.json()
            print(f"Order id={data_7["orderId"]}")
            print(f"App_id={data_4["serviceResponseList"][0]["personResponses"]["applicationNumber"]}")
            #print(json.dumps(response.json(), indent=2))

        else:
            print(f"❌ Failed7: {response.status_code}")
            print(response.text)
            raise Exception(f"request 7 faild with status code: {response.status_code} and response text: {response.text}")

        return {
                "app_no": data_4["serviceResponseList"][0]["personResponses"]["applicationNumber"],
                "order_no": data_7["orderId"],
                "payment_option": data_7["paymentOptionName"],
                # add submitted at in tasks
            }
    # #end of 7rd request
    finally:
        pass