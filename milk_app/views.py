from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView
from .models import Month, MilkRecord, Year
from django.views import View

# Create your views here.

class MilkHomeView(ListView):
    queryset = Year.objects.all().order_by('-created_at')
    template_name = 'index.html'
    context_object_name = 'years'

class YearRecordDetail(ListView):
    model = Month
    template_name = 'year-record-detail.html'
    context_object_name = 'months'

    def get_queryset(self):
        year_id = self.kwargs.get('year_id')
        year = get_object_or_404(Year, id=year_id)
        months = Month.objects.filter(year=year)
        return months

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        year_id = self.kwargs.get('year_id')
        year = get_object_or_404(Year, id=year_id)
        context["year"] = year
        return context
    
class MonthRecordDetail(ListView):
    model = MilkRecord
    template_name = 'month-record-detail.html'
    context_object_name = 'milk_records'

    def get_queryset(self):
        month_id = self.kwargs.get('month_id')
        month = get_object_or_404(Month, id=month_id)
        milk_records = MilkRecord.objects.filter(month=month)
        return milk_records
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        month_id = self.kwargs.get('month_id')
        month = get_object_or_404(Month, id=month_id)
        context["year"] = month.year
        context["month"] = month
        milk_records = MilkRecord.objects.filter(month=month)
        total_cost = 0
        for milk_record in milk_records:
            total_cost += milk_record.cost
        context["total_cost"] = total_cost
        return context

class AddMilkRecordView(CreateView):
    model = MilkRecord
    fields = ['quantity']  # ensure quantity is validated

    def form_valid(self, form):
        month_id = self.request.POST.get('month_id')
        month = get_object_or_404(Month, id=month_id)
        form.instance.month = month
        form.instance.rate = month.default_rate 

        # saving the object
        self.object = form.save()

        # quering all the records to return to the partial
        milk_records = MilkRecord.objects.filter(month=month)

        # returning total_cost to the partial for updating the total_cost in template
        total_cost = 0
        for milk_record in milk_records:
            total_cost += milk_record.cost
        return render(self.request, 'partials/milk-records-partials.html', {"milk_records": milk_records, 'total_cost': total_cost})

class MilkRecordUpdateView(UpdateView):
    model = MilkRecord

    
