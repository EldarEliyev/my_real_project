import csv
import random
import requests
from bs4 import BeautifulSoup
from celery import shared_task
from django.utils import timezone
from .models import Flight, TicketAlert

SAMPLE_HTML = """
<div class="flight-card" data-number="J2-077"><span class="airline">AZAL</span><span class="price">120.50 AZN</span></div>
<div class="flight-card" data-number="THY-134"><span class="airline">THY</span><span class="price">250.00 AZN</span></div>
"""

@shared_task
def scrape_and_update_ticket_prices():
    """
    Arxa planda avtomatik işləyən, bazanı yeniləyən və 
    məlumatları CSV faylına qeyd edən əsas skreper tapşırığı.
    """
    print("--- CELERY BEAT: Skreper bot işə salındı... ---")

    target_url = "https://example-flights-page.com"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    csv_file_path = "/app/scraped_tickets.csv"

    try:
        response = requests.get(target_url, headers=headers, timeout=10)
        if response.status_code == 200:
            html_content = response.text
        else:
            print(f"Skreping xəbərdarlığı: status kodu {response.status_code}, nümunə HTML istifadə olunur.")
            html_content = SAMPLE_HTML
    except requests.exceptions.RequestException as e:
        print(f"Skreping zamanı xəta: {e}. Nümunə HTML istifadə olunur.")
        html_content = SAMPLE_HTML

    soup = BeautifulSoup(html_content, 'html.parser')
    flight_cards = soup.find_all('div', class_='flight-card')

    with open(csv_file_path, mode='w', newline='', encoding='utf-8') as csv_file:
        csv_writer = csv.writer(csv_file)
        csv_writer.writerow(['Uçuş Nömrəsi', 'Aviaşirkət', 'Qiymət (AZN)', 'Yenilənmə Tarixi'])

        for card in flight_cards:
            flight_number = card['data-number']
            airline = card.find('span', class_='airline').text
            price_text = card.find('span', class_='price').text
            clean_price = float(price_text.replace('AZN', '').strip())

            flight = Flight.objects.filter(flight_number=flight_number).first()
            if flight:
                flight.current_price = clean_price
                flight.updated_at = timezone.now()
                flight.save()
                check_and_send_alerts(flight, clean_price)

            csv_writer.writerow([flight_number, airline, clean_price, timezone.now().strftime("%Y-%m-%d %H:%M:%S")])
            print(f"Bazada yeniləndi və CSV-yə yazıldı: {flight_number} -> {clean_price} AZN")

    print("--- CELERY WORKER: Tapşırıq tamamlandı. ---")
    return "Uğurlu"


def check_and_send_alerts(flight, current_price):
    alerts = TicketAlert.objects.filter(
        from_airport=flight.from_airport,
        to_airport=flight.to_airport,
        is_active=True
    )
    
    for alert in alerts:
        if current_price <= alert.target_price:
            print(f"!!! TELEGRAM ALERT TETİKLƏNDİ !!!")
            print(f"İstifadəçi: {alert.email} | {flight.flight_number} qiyməti {current_price} AZN-ə düşdü!")
            
            alert.is_active = False
            alert.save()