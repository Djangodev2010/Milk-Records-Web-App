from django.urls import path
from .views import MilkHomeView, YearMonthDetail, MilkRecordDetail, AddMilkRecordView, MilkRecordUpdateView, MilkRecordDeleteView, AddYearView, DeleteYearView, AddMonthView

urlpatterns = [
    # Homepage endpoint
    path('', MilkHomeView.as_view(), name='index'),

    # Month list of a particular year endpoint
    path('year-record-detail/<int:year_id>/', YearMonthDetail.as_view(), name='year-record-detail'),

    # Adding a new year endpoint
    path('add-year/', AddYearView.as_view(), name='add-year'),

    # Deleting year endpoint
    path('delete-year/<int:pk>/', DeleteYearView.as_view(), name='delete-year'),

    # milk_records of a particular month endpoint
    path('month-record-detail/<int:month_id>/', MilkRecordDetail.as_view(), name='month-record-detail'),

    # Adding month endpoint
    path('add-month', AddMonthView.as_view(), name='add-month'),

    # Adding a new milk_record endpoint
    path('add-milk-record/', AddMilkRecordView.as_view(), name='add-milk-record'),

    # Updating a milk_record endpoint
    path('update-milk-record/<int:pk>/', MilkRecordUpdateView.as_view(), name='update-milk-record'),

    # Deleting a milk_record endpoint
    path('delete-milk-record/<int:pk>/', MilkRecordDeleteView.as_view(), name='delete-milk-record'),
]

