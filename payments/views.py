import base64
from io import BytesIO

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
from django.shortcuts import render

from .models import Payment


def index(request):
    chart_type = request.GET.get('chart', 'line')

    payments = Payment.objects.select_related('payer').order_by('pay_date')

    dates = []
    amounts = []
    payer_names = []

    for payment in payments:
        dates.append(payment.pay_date.strftime('%d.%m.%Y'))
        amounts.append(float(payment.amount))
        payer_names.append(f'{payment.payer.last_name} {payment.payer.first_name}')

    plt.figure(figsize=(10, 5))

    if chart_type == 'bar':
        plt.bar(payer_names, amounts)
        plt.title('Величины платежей по плательщикам')
        plt.xlabel('Плательщик')
        plt.ylabel('Сумма платежа')
        plt.xticks(rotation=30, ha='right')
        button_text = 'Показать график по датам'
        button_url = '/'
    else:
        plt.plot(dates, amounts, marker='o')
        plt.title('Зависимость величины платежа от даты поступления')
        plt.xlabel('Дата платежа')
        plt.ylabel('Сумма платежа')
        plt.xticks(rotation=30, ha='right')
        button_text = 'Показать гистограмму по плательщикам'
        button_url = '/?chart=bar'

    plt.grid(True)
    plt.tight_layout()

    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)

    image_png = buffer.getvalue()
    buffer.close()
    plt.close()

    chart_image = base64.b64encode(image_png).decode('utf-8')

    context = {
        'chart_image': chart_image,
        'button_text': button_text,
        'button_url': button_url,
    }

    return render(request, 'payments/index.html', context)