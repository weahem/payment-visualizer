from django.db import models


class Payer(models.Model):
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    country = models.CharField(max_length=100, verbose_name='Страна')

    def __str__(self):
        return f'{self.last_name} {self.first_name}'

    class Meta:
        verbose_name = 'Плательщик'
        verbose_name_plural = 'Плательщики'


class Payment(models.Model):
    payer = models.ForeignKey(
        Payer,
        on_delete=models.CASCADE,
        related_name='payments',
        verbose_name='Плательщик'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Сумма платежа'
    )
    percent = models.IntegerField(verbose_name='Процент')
    pay_date = models.DateTimeField(verbose_name='Дата платежа')

    def __str__(self):
        return f'{self.payer} — {self.amount}'

    class Meta:
        verbose_name = 'Платеж'
        verbose_name_plural = 'Платежи'
        ordering = ['pay_date']