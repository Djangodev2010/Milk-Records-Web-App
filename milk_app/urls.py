from django.urls import path
from .views import MilkHomeView, YearRecordDetail, MonthRecordDetail, AddMilkRecordView, MilkRecordUpdateView, MilkRecordDeleteView

urlpatterns = [
    path('', MilkHomeView.as_view(), name='index'),
    path('year-record-detail/<int:year_id>/', YearRecordDetail.as_view(), name='year-record-detail'),
    path('month-record-detail/<int:month_id>/', MonthRecordDetail.as_view(), name='month-record-detail'),
    path('add-milk-record/', AddMilkRecordView.as_view(), name='add-milk-record'),
    path('update-milk-record/<int:pk>/', MilkRecordUpdateView.as_view(), name='update-milk-record'),
    path('delete-milk-record/<int:pk>/', MilkRecordDeleteView.as_view(), name='delete-milk-record'),
]

