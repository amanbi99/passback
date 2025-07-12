headers = [
    {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "en-US,en;q=0.9",
    "access-control-allow-credentials": "true",
    "cache-control": "no-cache",
    "origin": "https://www.ethiopianpassportservices.gov.et",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.ethiopianpassportservices.gov.et/",
    "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    },
    {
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

]


marital_code = {
    'Single': 0,
    'Married': 1,
    'Divorced': 2,
    'Widowed': 3
}

payment_code = {
    'cbe': 13,
    'cbe_birr': 9,
    'tele': 17
}

site_codes = { # (officeId, deliverySiteId)
            "Addis Ababa": (24, 1),
            "samara": (29, 17),
            "Bahir Dar": (25, 10),
            "Dessie": (27, 6),
            "Hossana": (39, 19),
            "Dire Dawa": (34, 14),
            "Gambella": (37, 18),
            "Adama": (32, 12),
            "Jimma": (33, 13),
            "Hawassa": (28, 16),
            "Jigjiga": (31, 1),
            # "Wolaita Sodo": "South Ethiopia Regional State",
            "Mekelle": (26, 11),
        }