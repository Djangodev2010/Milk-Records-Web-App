from django.db import models

# Create your models here.

MONTHS = [
    ('January', 'January'),
    ('February', 'February'),
    ('March', 'March'),
    ('April', 'April'),
    ('May', 'May'),
    ('June', 'June'),
    ('July', 'July'),
    ('August', 'August'),
    ('September', 'September'),
    ('October', 'October'),
    ('November', 'November'),
    ('December', 'December')
]

class Year(models.Model):
    name = models.CharField(default="")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Month(models.Model):
    name = models.CharField(default="", choices=MONTHS)
    default_rate = models.IntegerField(default=60)
    year = models.ForeignKey(Year, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = 'Months'

    def __str__(self):
        return self.name + '-' + self.year.name

class MilkRecord(models.Model):
    month = models.ForeignKey(Month, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)
    rate = models.IntegerField(default=0, null=True, blank=True)
    cost = models.IntegerField(default=0, null=True, blank=True)

    class Meta:
        verbose_name_plural = 'MilkRecords'

    def __str__(self):
        return self.month.name + '-' + self.month.year.name + ': ' + str(self.quantity) + 'L'

    def save(self, *args, **kwargs):
        if not self.rate:
            self.rate = self.month.default_rate
        self.cost = self.rate * self.quantity
        return super().save(*args, **kwargs)
        



