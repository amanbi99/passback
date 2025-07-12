import requests
import json
from datetime import datetime, time, timezone, timedelta
from random import choice
import timeit
from utils import RotatingSession
start = timeit.default_timer()

# headers = {
#     "accept": "application/json, text/plain, */*",
#     "accept-encoding": "gzip, deflate, br, zstd",
#     "accept-language": "en-US,en;q=0.9",
#     "access-control-allow-credentials": "true",
#     "origin": "https://www.ethiopianpassportservices.gov.et",
#     "cache-control": "no-cache",
#     "pragma": "no-cache",
#     "priority": "u=1, i",
#     "referer": "https://www.ethiopianpassportservices.gov.et/",
#     "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
#     "sec-ch-ua-mobile": "?0",
#     "sec-ch-ua-platform": "\"Windows\"",
#     "sec-fetch-dest": "empty",
#     "sec-fetch-mode": "cors",
#     "sec-fetch-site": "cross-site",
#     "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
# }

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Access-Control-Allow-Credentials": "true",
    "Origin": "https://www.ethiopianpassportservices.gov.et",
    "Connection": "keep-alive",
    "Referer": "https://www.ethiopianpassportservices.gov.et/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "cross-site",
    "Priority": "u=0",
}


with requests.Session() as sessio:
    session=RotatingSession(headers=headers)

    #session.headers.update(headers)
    #first request - > get office id and min max days for some reason
    # url_1 = "https://ethiopianpassportapi.ethiopianairlines.com/Master/api/V1.0/AdvancedRestriction/GetAll"
    # #response = requests.get(url_1, headers=get_headers)
    # response = session.get(url_1, timeout=20)

    # #Decode and print response
    # if response.ok:
    #     data_1 = response.json()
    #     print("✅ response1:")
    #     #print("✅ response1:", data_1)
    # else:
    #     print(f"❌ Request failed1: {response.status_code}")
    #     print(f"{response.text}")
    # # end of first request



    # second request - > send office id and min max days to get appointment date and time with timeslot id.. a lot of data here
    office_id = 25  # ✅ from applicant data can find value from second to last select input
    # office_param = [r for r in data_1["advancedRestrictions"] if r["officeId"] == office_id][0]
    today_21 = datetime.combine(datetime.now(timezone.utc).date(), time(21, 0, 0, 0, tzinfo=timezone.utc))
    # Send POST request
    payload = { # -> data from first request
        "startDate": (today_21 + timedelta(days=2 )).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
        "endDate": (today_21 + timedelta(days=365 )).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
        "requestTypeId": 2,
        "officeId": office_id,
        "noOfApplicants": 1
    }
    url_2 = "https://ethiopianpassportapi.ethiopianairlines.com/Schedule/api/V1.0/Schedule/GetAvailableDateAndTimes"
    response = session.post(url_2, json=payload, timeout=20)

    # Handle response
    if response.ok:
        data_2 = response.json()
        print("✅ Response2:")
        print(data_2)
        print(f"available dates={len(data_2["availableDateAndTimes"])}")
        
        #print(json.dumps(response.json(), indent=2))
    else:
        print(f"❌ Failed 2: {response.status_code}")
        print(response.text)
    session.close()
    exit()
    # end of second request

    chosen_date = choice(data_2["availableDateAndTimes"][:5])
    chosen_time = choice(chosen_date["durations"])
    #3rd request -> send apointment date data and get appointmentResponse id
    payload = { # date and time data from second request
                "id":0,
            "date": "2025-09-18",
            "durationId": 847,
            "dateTimeFormat":"yyyy-MM-dd",
            "noOfApplicants":1,
            "officeId":office_id,
            "requestTypeId":2
            }
    url_3 = "https://ethiopianpassportapi.ethiopianairlines.com/Schedule/api/V1.0/Schedule/SubmitAppointment"
    response = session.post(url_3, json=payload, timeout=20)

    # Handle response
    if response.ok:
        print("✅ Response3:")
        data_3 = response.json()
        #print(json.dumps(response.json(), indent=2))
    else:
        print(f"❌ Failed 3: {response.status_code}")
        print(response.text)

    #end of 3rd request

    #4th request -> send main applicant data and get confirmation also this where we get suffix for app id also id for attachments
    deliverySiteId = 10 # ✅ get from applicant, can find value in the last select input
    payload = {
        "requestId": 0,
        "requestMode": 0,
        "officeId": office_id, #office id
        "deliverySiteId": deliverySiteId,
        "requestTypeId": 2,
        "appointmentIds": [data_3["appointmentResponses"][0]["id"]], #data from prev request
        "userName": "",
        "deliveryDate": "",
        "status": 0,
        "confirmationNumber": "",
        "applicants": [
            {
                "personId": 0,
                "firstName": "Amha".upper(), # from applicant
                "middleName": "Werku".upper(), # from applicant
                "lastName": "Bayew".upper(), # from applicant
                "geezFirstName": "Amha", # from applicant
                "geezMiddleName": "Werku", # from applicant
                "geezLastName": "Bayew", # from applicant
                "dateOfBirth": "1995-04-16", # from applicant
                "gender": 1, # from applicant male = 1, female = 0
                "nationalityId": 1, # 1 = Eth
                "height": "",
                "eyeColor": "",
                "hairColor": "",
                "occupationId": None,
                "birthPlace": "Desse", # from applicant
                "birthCertificateId": "65456466", # from applicant
                "photoPath": "",
                "employeeID": "",
                "applicationNumber": "",
                "organizationID": "",
                "isUnder18": False, # from applicant
                "isAdoption": False,
                "passportNumber": "",
                "isDatacorrected": False,
                "passportPageId": 1, # optional(from applicant) 1=32 pages this wont matter just set to one
                "correctionType": 0,
                "maritalStatus": 0, #from applicant 0 = single, 1 = married
                "phoneNumber": "0926525171", #from applicant
                "email": "amahbi99@gmail.com", #from applicant
                "requestReason": 0,
                "address": {
                    "personId": 0,
                    "addressId": 0,
                    "city": "Desse", #from applicant
                    "region": "Amhara", #from applicant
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
    response = session.post(url_4, json=payload, timeout=20)

    # Handle response
    if response.ok:
        data_4 = response.json()
        print("✅ Response4:")
        #print(json.dumps(response.json(), indent=2))
    else:
        print(f"❌ Failed4: {response.status_code}")
        print(response.text)

# end of 4th





#6 request - > file_attachment uses 4th data (not tested)
    url_6 = "https://ethiopianpassportapi.ethiopianairlines.com/Request/api/V1.0/RequestAttachments/UploadAttachment"

    data = {
        "personRequestId": data_4["serviceResponseList"][0]["personResponses"]["requestPersonId"],  # Add once for both if server accepts it like that
        # this id is from the 4th request
    }

    with open("C:\\test pic\\scan0781.jpg", "rb") as file1, open("C:\\test pic\\scan0781.jpg", "rb") as file2:
        files = [
            #id file, "10" with binary file upload (9 if under_18 == true)
            ("10", ("id.jpg", file1, "image/jpeg")),
            ("11", ("bc.jpg", file2, "image/jpeg")),
        ]
        response = session.post(url_6, data=data, files=files, timeout=20) 

    # Check the result
    if response.ok:
        print("✅ Upload successful!6")
        stop = timeit.default_timer()
        print(f"Time taken: {stop - start} seconds")
        data_6 = response.json()
        #print(response.json())
    else:
        print(f"❌ Upload failed6: {response.status_code}")
        print(response.text)

#end of 6

#final 7 request -> payment request

    payload = { # we get submission data from here
        "FirstName": "Amha".upper(), # from applicant
        "LastName": "Bayew".upper(), # from applicant
        "Email": "amahbi99@gmail.com", # from applicant
        "Phone": "+251" + "0926525171"[1:], #from applicant
        "Amount": 5000, #from 5th (just hard code it wont matter)
        "Currency": "ETB",
        "City": "Addis Ababa", #from applicant adress city
        "Country": "ET",
        "Channel": "Mobile",
        "PaymentOptionsId": 13, #from applicant 13 = cbe, 9 = cbe_birr, 17 telebirr
        "requestId": data_4["serviceResponseList"][0]["requestId"] # from 4th request
    }
    url_7 = "https://ethiopianpassportapi.ethiopianairlines.com/Payment/api/V1.0/Payment/OrderRequest"
    response = session.post(url_7, json=payload, timeout=30)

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

# #end of 7rd request


#5 request - > get payment detail(amount)... uses a get url query param this doesnt matter for the momment
# url_5 = "https://ethiopianpassportapi.ethiopianairlines.com/Master/api/V1.0/ServicePrice/GetPriceForRequest?requestId=8972840" # get param id from 4th (not tested)
# response = requests.get(url_5, headers=get_headers)

# #Decode and print response
# if response.ok:
#     data = response.json()
#     print("✅ API responded with:", data)
# else:
#     print(f"❌ Request failed: {response.status_code}")
# end of 5 request

stop = timeit.default_timer()
print(f"Time taken: {stop - start} seconds")