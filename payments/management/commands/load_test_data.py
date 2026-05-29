from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_datetime

from payments.models import Payer, Payment


class Command(BaseCommand):
    help = 'Загрузка тестовых данных'

    def handle(self, *args, **kwargs):
        Payment.objects.all().delete()
        Payer.objects.all().delete()

        payers = [
            {'id': 1, 'first_name': 'Ivan', 'last_name': 'Ivanov', 'country': 'Russia'},
            {'id': 2, 'first_name': 'Alexey', 'last_name': 'Smirnov', 'country': 'Russia'},
            {'id': 3, 'first_name': 'Sergey', 'last_name': 'Sidorov', 'country': 'USA'},
            {'id': 4, 'first_name': 'Dmitry', 'last_name': 'Petrov', 'country': 'USA'},
            {'id': 5, 'first_name': 'Oleg', 'last_name': 'Kolovin', 'country': 'Germany'},
        ]

        for payer in payers:
            Payer.objects.create(**payer)

        payments = [
            {
                'id': 1,
                'payer_id': 5,
                'amount': 100.00,
                'percent': 13,
                'pay_date': '2018-08-11 10:37:50+03:00'
            },
            {
                'id': 2,
                'payer_id': 2,
                'amount': 130.53,
                'percent': 18,
                'pay_date': '2018-08-15 15:32:43+03:00'
            },
            {
                'id': 3,
                'payer_id': 4,
                'amount': 55.11,
                'percent': 13,
                'pay_date': '2018-09-01 09:30:35+03:00'
            },
            {
                'id': 4,
                'payer_id': 1,
                'amount': 67.27,
                'percent': 13,
                'pay_date': '2018-09-04 19:25:11+03:00'
            },
            {
                'id': 5,
                'payer_id': 3,
                'amount': 143.74,
                'percent': 22,
                'pay_date': '2018-09-11 11:32:59+03:00'
            },
        ]

        for payment in payments:
            Payment.objects.create(
                id=payment['id'],
                payer_id=payment['payer_id'],
                amount=payment['amount'],
                percent=payment['percent'],
                pay_date=parse_datetime(payment['pay_date'])
            )

        self.stdout.write(self.style.SUCCESS('Тестовые данные успешно загружены'))