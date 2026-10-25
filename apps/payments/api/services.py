
import requests
from django.conf import settings


def create_khalti_url( #Sends the purchase and customer details to Khalti and receives a payment URL.
    amount,
    purchase_order_id,
    purchase_order_name,
    customer_name,
    customer_email,
    customer_phone,
):
    url = "https://dev.khalti.com/api/v2/epayment/initiate/"

    payload = {
        "return_url": "http://localhost:8000/api/payments/callback/",
        "website_url": "http://localhost:8000/",
        "amount": amount,
        "purchase_order_id": purchase_order_id,
        "purchase_order_name": purchase_order_name,
        "customer_info": {
            "name": customer_name,
            "email": customer_email,
            "phone": customer_phone,
        },
    }

    print("Khalti key loaded:", bool(settings.KHALTI_SECRET_KEY))

    headers = {
        "Authorization": f"Key {settings.KHALTI_SECRET_KEY}",
        "Content-Type": "application/json", #This tells Khalti that the request body contains JSON data.
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=30,
    )

    print("Khalti request amount:", payload["amount"])
    print("Khalti response status:", response.status_code)

    try:
        response.raise_for_status()
    except requests.HTTPError:
        print("Khalti status code:", response.status_code)
        print("Khalti response:", response.text)
        raise

    return response.json()




def verify_khalti_payment(pidx):
    url = "https://dev.khalti.com/api/v2/epayment/lookup/"

    payload = {
        "pidx": pidx,
    }

    headers = {
        "Authorization": f"Key {settings.KHALTI_SECRET_KEY}",
        "Content-Type": "application/json",
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=30,
    )

    response.raise_for_status()
    print("Khalti response body:", response.text)
    return response.json()
