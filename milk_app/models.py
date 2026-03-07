from django.db import models

# Create your models here.

# A list of months to select from to create a new month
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
    """ Year model storing all the different years """

    name = models.CharField(default="")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Month(models.Model):
    """ Month model storing all the months related to a particular month """

    name = models.CharField(default="", choices=MONTHS)
    default_rate = models.IntegerField(default=60)
    year = models.ForeignKey(Year, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = 'Months'

    def __str__(self):
        return self.name + '-' + self.year.name

class MilkRecord(models.Model):
    """ MilkRecord model storing all the milk_records related to a particular month of a year"""

    month = models.ForeignKey(Month, on_delete=models.CASCADE)
    quantity = models.DecimalField(default=0, decimal_places=2, max_digits=6)
    rate = models.IntegerField(default=0, null=True, blank=True)
    cost = models.IntegerField(default=0, null=True, blank=True)

    class Meta:
        verbose_name_plural = 'MilkRecords'

    def __str__(self):
        return self.month.name + '-' + self.month.year.name + ': ' + str(self.quantity) + 'L'

    # Using the save() method to set the rate of the milk_record according to the default_rate
    # of its month and calculating its cost
    def save(self, *args, **kwargs):
        if not self.rate:
            self.rate = self.month.default_rate
        self.cost = self.rate * self.quantity
        return super().save(*args, **kwargs)
        



