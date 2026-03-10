from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView
from django.views.generic.edit import UpdateView, DeleteView
from .models import Month, MilkRecord, Year
from django.contrib import messages

# Create your views here.

class MilkHomeView(ListView):
    """ Display all the years in ascending order """
    queryset = Year.objects.all().order_by('-created_at')
    template_name = 'index.html'
    context_object_name = 'years'

class AddYearView(CreateView):
    model = Year
    fields = ['name']
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        if Year.objects.filter(name=form.instance.name).exists():
            messages.error(self.request, 'A similar year already exists!')
            return self.form_invalid(form)
        self.object = form.save()
        # Check if the request is an HTMX request and if it is then return the partial
        if self.request.headers.get('HX-Request') == 'true':
            years = Year.objects.all()
            return render(self.request, 'partials/year-partials.html', {"years": years})

        # Else redirect normally
        return super().form_valid(form)
    
    def form_invalid(self, form):
        years = Year.objects.all()
        if self.request.headers.get('HX-Request') == 'true':
            return render(self.request, 'partials/year-partials.html', context={'years': years})
        return super().form_invalid(form)
    

class DeleteYearView(DeleteView):
    """ Delete a particular year """
    model = Year
    
    def delete(self, request, *args, **kwargs):
        year_id = request.POST.get('year_id')
        year = Year.objects.get(id=year_id)
        year.delete()
        if request.headers.get('HX-Request'):
            years = Year.objects.all()
            return render(request, 'partials/year-partials.html', context={'years': years})

        return super().delete(request, *args, **kwargs)

    def get_success_url(self):
        return reverse('index')

class YearMonthDetail(ListView):
    """ Display all the months of a year according to the date they were created """
    model = Month
    template_name = 'year-record-detail.html'
    context_object_name = 'months'

    def get_queryset(self):
        year_id = self.kwargs.get('year_id')
        year = get_object_or_404(Year, id=year_id)
        months = Month.objects.filter(year=year)
        return months

    # Return the year itself to display in the heading
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        year_id = self.kwargs.get('year_id')
        year = get_object_or_404(Year, id=year_id)
        context["year"] = year
        return context

class AddMonthView(CreateView):
    """ Add new months for a particular year """
    model = Month
    fields = ['name', 'default_rate']
    template_name = 'year-record-detail.html'

    # Setting the month's year field equal to the year that the user currently is in
    def form_valid(self, form):
        # Getting the year object with the id
        year_id = self.request.POST.get('year_id')
        year = Year.objects.get(id=year_id)

        # Setting the relation between the new instance and the year
        form.instance.year = year

        # Checking if the monnth already exists or not
        if Month.objects.filter(name=form.instance.name, year=year).exists():
            #If month already exists then return an error to the template
            form.add_error('name', 'A month with that name already exists!')
            messages.error(self.request, 'Cannot create another month with the same name!')
            return self.form_invalid(form)
        
        # Else save the month object
        self.object = form.save()

        # Checking if the request is an HTMX request
        if self.request.headers.get('HX-Request') == 'true':

            # If it is then we will return the month partial instead of the entire template
            # to update the page without refreshing with HTMX 
            months = Month.objects.filter(year=year)
            return render(self.request, 'partials/month-partials.html', context={'months': months, 'year': year})
        
        # Else just return to form_valid()
        return super().form_valid(form)

    # Overriding the form_invalid() to return the partial in case of invalid form instead of
    # the entire template if the request is an HTMX request
    def form_invalid(self, form):
        year_id = self.request.POST.get('year_id')
        year = Year.objects.get(id=year_id)
        if self.request.headers.get('HX-Request') == 'true':
            months = Month.objects.filter(year=year)
            return render(self.request, 'partials/month-partials.html', context={'months': months})
        return super().form_invalid(form)

class MilkRecordDetail(ListView):
    """ Display all the milk_records of a particular month """
    model = MilkRecord
    template_name = 'month-record-detail.html'
    context_object_name = 'milk_records'

    # Sorting the milk_records according to their particular month using the 
    # month's unique id
    def get_queryset(self):
        month_id = self.kwargs.get('month_id')

        # Getting the month object
        month = get_object_or_404(Month, id=month_id)

        #Sorting all the milk_records related to the month object
        milk_records = MilkRecord.objects.filter(month=month)
        return milk_records
    
    # Getting the month and year that the milk_records belong to and sending them to the frontend
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        month_id = self.kwargs.get('month_id')
        month = get_object_or_404(Month, id=month_id)
        context["year"] = month.year
        context["month"] = month

        # Filtering the milk_records by month to get the total_cost of milk of a month
        milk_records = MilkRecord.objects.filter(month=month)

        # Loopinng through all the filtered records and adding their cost to the total_cost
        # and returning it
        total_cost = 0
        for milk_record in milk_records:
            total_cost += milk_record.cost
        context["total_cost"] = total_cost
        return context

class AddMilkRecordView(CreateView):
    """ Creating new milk_records for a particular month """
    model = MilkRecord
    fields = ['quantity', 'rate']  # ensure quantity is validated

    # Setting the month of the milk_record and ensuring that the rate matches with the
    # default rate of the month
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
    """ Updating individual milk_records with the help of htmx"""

    model = MilkRecord
    fields = ['quantity', 'rate']

    def form_valid(self, form):
        self.object = form.save()
        month = self.object.month
        # Check if the request is an HTMX request and if it is then return the partial
        if self.request.headers.get('HX-Request') == 'true':
            
            # Recalculating the new total_cost
            milk_records = MilkRecord.objects.filter(month=month)
            total_cost = 0
            for milk_record in milk_records:
                total_cost += milk_record.cost
            return render(self.request, 'partials/milk-records-partials.html', {"milk_records": milk_records, 'total_cost': total_cost})

        # Else redirect normally
        return super().form_valid(form)
    

    def get_success_url(self):
        return reverse('month-record-detail', kwargs={'month_id': self.object.month.id})

class MilkRecordDeleteView(DeleteView):
    """ Deleting individual milk_records """

    model = MilkRecord

    def delete(self, request, *args, **kwargs):

        # Get the object to store its month and delete it afterwards
        self.object = self.get_object()
        month = self.object.month
        self.object.delete()
        # Check if the request is an HTMX request and if it is then return the partial
        if self.request.headers.get('HX-Request') == 'true':

            # Recalculating the new total_cost
            milk_records = MilkRecord.objects.filter(month=month)
            total_cost = 0
            for milk_record in milk_records:
                total_cost += milk_record.cost
            return render(self.request, 'partials/milk-records-partials.html', {"milk_records": milk_records, 'total_cost': total_cost})

        return super().delete(request, *args, **kwargs)

    def get_success_url(self):
        month_id = self.object.month.id
        return reverse('month-record-detail', kwargs={'month_id': month_id})
