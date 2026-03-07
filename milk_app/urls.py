from django.urls import path
from .views import MilkHomeView, YearRecordDetail, MonthRecordDetail, AddMilkRecordView, MilkRecordUpdateView, MilkRecordDeleteView, AddYearView, DeleteYearView

urlpatterns = [
    # Homepage endpoint
    path('', MilkHomeView.as_view(), name='index'),

    # Year list endpoint
    path('year-record-detail/<int:year_id>/', YearRecordDetail.as_view(), name='year-record-detail'),

    # Adding a new year endpoint
    path('add-year/', AddYearView.as_view(), name='add-year'),

    # Deleting year endpoint
    path('delete-year/<int:pk>/', DeleteYearView.as_view(), name='delete-year'),

    # Month list of a particular year endpoint
    path('month-record-detail/<int:month_id>/', MonthRecordDetail.as_view(), name='month-record-detail'),

    # Adding a new milk_record endpoint
    path('add-milk-record/', AddMilkRecordView.as_view(), name='add-milk-record'),

    # Updating a milk_record endpoint
    path('update-milk-record/<int:pk>/', MilkRecordUpdateView.as_view(), name='update-milk-record'),

    # Deleting a milk_record endpoint
    path('delete-milk-record/<int:pk>/', MilkRecordDeleteView.as_view(), name='delete-milk-record'),
]

