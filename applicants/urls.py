from django.urls import path
from .views import *

urlpatterns = [
	path('check/', check, name="check"),
    path('ajax/load-constituencies/', load_constituencies, name='ajax_load_constituencies'),
    path('profile/', personal_detail, name="profile"),
    path('ps_serving/', ps_serving, name="ps_serving"),

    path('ajax/load-constituencies/', load_constituencies, name='ajax_load_constituencies'),
    path('ajax/load-station-counties/', load_station_counties, name='ajax_load_station_counties'),
    path('ajax/load-sub-counties1/', load_sub_counties1, name='ajax_load_sub_counties1'),
    path('ajax/load-sub-counties2/', load_sub_counties2, name='ajax_load_sub_counties2'),
    path('ajax/load-sub-counties/', load_sub_counties, name='ajax_load_sub_counties'),
    path('ajax/load-wards/', load_wards, name='ajax_load_wards'),
    #apply
    path('positions/', positions, name="positions"),
   # path('declaration/', declaration, name="declaration"),

    path('profile/', personal_detail, name="profile"),
    path('current-employment-sector/', ps_serving, name="ps_serving"),

    #Academic Details
    path('academic-details/', academic_details, name="academic_details"),
    path('update_academic/<int:pk>', update_academic, name='update_academic'),
    path('delete_academic/<int:pk>', delete_academic, name='delete_academic'),
    path('add_academic/', add_academic, name='add_academic'),

    #Work History
    path('work-experience/', employment_history, name="employment_history"),
    path('add_employment/', add_employment, name='add_employment'),
    path('update_employment/<int:pk>', update_employment, name='update_employment'),
    path('delete_employment/<int:pk>', delete_employment, name='delete_employment'),


    path('duties-skills/', duties_abilities, name="duties_abilities"),
    path('add_duties_abilities/', add_duties_abilities, name='add_duties_abilities'),
    path('update_duties_abilities/<int:pk>', update_duties_abilities, name='update_duties_abilities'),
    path('delete_duties_abilities/<int:pk>', delete_duties_abilities, name='delete_duties_abilities'),


    path('professional-membership/', professional_membership, name="professional_membership"),
    path('add_membership/', add_membership, name='add_membership'),
    path('update_membership/<int:pk>', update_membership, name='update_membership'),
    path('delete_membership/<int:pk>', delete_membership, name='delete_membership'),

    path('professional-qualifications/', professional_qualifications, name="professional_qualifications"),
    path('add_professional/', add_professional, name='add_professional'),
    path('update_professional/<int:pk>', update_professional, name='update_professional'),
    path('delete_professional/<int:pk>', delete_professional, name='delete_professional'),


    path('relevant-qualifications/', relevant_qualifications, name="relevant_qualifications"),
    path('add_relevant/', add_relevant, name='add_relevant'),
    path('update_relevant/<int:pk>', update_relevant, name='update_relevant'),
    path('delete_relevant/<int:pk>', delete_relevant, name='delete_relevant'),

    path('referees/', referees, name="referees"),
    path('add_referee/', add_referee, name='add_referee'),
    path('update_referee/<int:pk>', update_referee, name='update_referee'),
    path('delete_referee/<int:pk>', delete_referee, name='delete_referee'),

    path('documents/', documents, name="documents"),
    path('delete_document/<int:pk>', delete_document, name='delete_document'),
    path('complete/<int:id>/<slug:slug>/', complete, name="complete"),
    path('my-applications/', my_applications, name="my_applications"),
    path('cancel_application/<int:id>/<slug:pk>/', cancel_application, name="cancel_application"),
    
]