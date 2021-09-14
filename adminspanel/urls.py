from django.urls import path
from .views import *

urlpatterns = [
    path('staffdashboard/', staffdashboard, name='staffdashboard'),
    path('jobdashboard/<int:id>/<slug:slug>/', jobdashboard, name="jobdashboard"),
    path('shortlisted-applicants/<slug:slug>/<int:id>/', shortlisted, name='shortlisted'),
    path('applicants-to-shortlist/<slug:slug>/<int:id>/', to_shortlist, name='to_shortlist'),
	path('rejected-applicants/<slug:slug>/<int:id>/', rejected, name='rejected'),
    path('<int:id>/<slug:slug>/applicants-list/', applicants, name="applicants"),
    path('female-applicants/<int:id>/<slug:slug>/', female_applicants, name='female'),
	path('male-applicants/<int:id>/<slug:slug>/', male_applicants, name='male'),
    path('applicant_profile/<slug:pk>', applicant_profile, name='applicant_profile'),
    path('conduct-shortlisting/<slug:slug>/<int:id>/', conduct_shortlisting, name='shortlist'),
    path('do-shortlisting/<slug:slug>/<int:id>/', do_shortlisting, name='do_shortlist'),
    path('shortlist_applicant/<slug:slug>/<int:pk>/<slug:id>/', shortlist_applicant, name='shortlist_applicant'),
    path('complete_shortlist_applicant/<slug:slug>/<int:pk>/<slug:id>/', complete_shortlist_applicant, name='complete_shortlist_applicant'),
    path('complete_screening/<slug:slug>/<int:pk>/<slug:id>/', complete_screening, name='complete_screening'),
    path('complete_screeningnew/<slug:slug>/<int:pk>/<slug:id>/', complete_screeningnew, name='complete_screeningnew'),
    path('straight_reject/<slug:slug>/<int:pk>/<slug:id>/', straight_reject, name='straight_reject'),
    path('basic-results/<slug:slug>/<int:id>/', basic_results, name="basic_results"),
    path('shortlisting-rankings/<slug:slug>/<int:id>/', shortlisting_rankings, name="shortlisting_rankings"),
    path('applicant-shortlist/<slug:slug>/<int:pk>/<slug:id>/', applicantshortlist, name='applicantshortlist'),
    path('disable-applicants/<slug:slug>/<int:id>/', disabled_applicants, name="disabled_applicants"),


    path('conduct-pending-shortlisting/<slug:slug>/<int:id>/', conduct_pending_shortlisting, name='conduct_pending_shortlisting'),
	path('conduct-rejected-shortlisting/<slug:slug>/<int:id>/', conduct_rejected_shortlisting, name='conduct_rejected_shortlisting'),
	path('conduct-shortlisted-shortlisting/<slug:slug>/<int:id>/', conduct_shortlisted_shortlisting, name='conduct_shortlisted_shortlisting'),
    path('rej_shortlist_applicant/<slug:slug>/<int:pk>/<slug:id>/', rej_shortlist_applicant, name='rej_shortlist_applicant'),
	path('pen_shortlist_applicant/<slug:slug>/<int:pk>/<slug:id>/', pen_shortlist_applicant, name='pen_shortlist_applicant'),
    
    
    path('short_shortlist_applicant/<slug:slug>/<int:pk>/<slug:id>/', short_shortlist_applicant, name='short_shortlist_applicant'),
    path('conduct_shortlisted_solved_shortlisting/<slug:slug>/<int:pk>/<slug:id>/', conduct_shortlisted_solved_shortlisting, name='conduct_shortlisted_solved_shortlisting'),
	path('conduct_rejected_solved_shortlisting/<slug:slug>/<int:pk>/<slug:id>/', conduct_rejected_solved_shortlisting, name='conduct_rejected_solved_shortlisting'),
	path('conduct_shortlisted_solved2_shortlisting/<slug:slug>/<int:pk>/<slug:id>/', conduct_shortlisted_solved2_shortlisting, name='conduct_shortlisted_solved2_shortlisting'),
	path('conduct_pending_solved_shortlisting/<slug:slug>/<int:pk>/<slug:id>/', conduct_pending_solved_shortlisting, name='conduct_pending_solved_shortlisting'),
	path('conduct_shortlisted_solved3_shortlisting/<slug:slug>/<int:pk>/<slug:id>/', conduct_shortlisted_solved3_shortlisting, name='conduct_shortlisted_solved3_shortlisting'),

    path('pending-applicants/<slug:slug>/<int:id>/', pending, name='pending'),
    path('rejected-applicants/<slug:slug>/<int:id>/', rejected, name='rejected'),
	path('conduct_shortlisted_solved4_shortlisting/<slug:slug>/<int:pk>/<slug:id>/', conduct_shortlisted_solved4_shortlisting, name='conduct_shortlisted_solved4_shortlisting'),
    path('move_to_shortlisted/<slug:slug>/<int:pk>/<slug:id>/', move_to_shortlisted, name='move_to_shortlisted'),
    path('communicatin-desk/', broadcast_messages, name='broadcast_messages'),
    path('send-message/', send_broadcast_message, name='send_broadcast_message'),

    path('county_reports/<slug:slug>/<int:id>/', county_reports, name='county_reports'),
    path('applicants_distribution/', applicants_distribution, name='applicants_distribution'),
    path('shortlisted_distribution/', shortlisted_distribution, name='shortlisted_distribution'),
    path('shortlisted_per_tribe_distribution/', shortlisted_per_tribe_distribution, name='shortlisted_per_tribe_distribution'),
    path('shortlisted_per_gender_distribution/', shortlisted_per_gender_distribution, name='shortlisted_per_gender_distribution'),

	path('tribe_reports/<slug:slug>/<int:id>/', tribe_reports, name='tribe_reports'),
    path('shortlists_per_county_gender/<slug:slug>/<int:id>/', shortlists_per_county_gender, name='shortlists_per_county_gender'),
    path('shortlists_female_county/<slug:slug>/<int:id>/', shortlists_female_county, name='shortlists_female_county'),
    path('shortlists_with_disability/<slug:slug>/<int:id>/', shortlists_with_disability, name='shortlists_with_disability'),
    path('rejected_per_county/<slug:slug>/<int:id>/', rejected_per_county, name='rejected_per_county'),
    path('shortlisted_per_county/<slug:slug>/<int:id>/', shortlisted_per_county, name='shortlisted_per_county'),
    path('shortlists_per_county/<slug:slug>/<int:id>/', shortlists_per_county, name='shortlists_per_county'),


    #Interview
    path('interview-scores/<slug:slug>/<int:id>/', interview_scores, name='interview_scores'),
    path('interviewed/<slug:slug>/<int:id>/', interviewed, name='interviewed'),
    path('interviewed_with_disability/<slug:slug>/<int:id>/', interviewed_with_disability, name='interviewed_with_disability'),
    # path('female_interviewed_female_county/<slug:slug>/<int:id>/', female_interviewed_female_county, name='female_interviewed_female_county'),
    #path('interviewed_per_county_gender/<slug:slug>/<int:id>/', interviewed_per_county_gender, name='interviewed_per_county_gender'),
    path('interviewed_per_county/<slug:slug>/<int:id>/', interviewed_per_county, name='interviewed_per_county'),
    path('interviewed_per_gender/<slug:slug>/<int:id>/', interviewed_per_gender, name='interviewed_per_gender'),
    # path('reports/<slug:slug>/<int:id>/', reports, name='reports'),

]