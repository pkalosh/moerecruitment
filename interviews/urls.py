from django.urls import path
from .views import *

urlpatterns = [
	
	path('intstructions/<slug:slug>/', interview, name="interview"),
	path('candidates-to-interview/<slug:slug>/<int:id>/', candidates_to_interview, name="conduct_interview"),
	path('general-questions/<slug:slug>/<slug:pk>/', general_questions, name="general_questions"),
	path('technical-questions/<slug:slug>/<slug:pk>/', technical_questions, name="technical_questions"),
	path('problemsolving-questions/<slug:slug>/<slug:pk>/', problemsolving_questions, name="problemsolving_questions"),
	path('behavioral-questions/<slug:slug>/<slug:pk>/', behavioral_questions, name="behavioral_questions"),
	path('leadership-questions/<slug:slug>/<slug:pk>/', leadership_questions, name="leadership_questions"),
	path('final-step/<slug:slug>/<slug:pk>/', complete_interview, name="complete_interview"),
	path('basic-results/<slug:slug>/', basic_results, name="basic_results"),
	path('interview-rankings/<slug:slug>/', interview_rankings, name="interview_rankings"),
	path('interview-decline/<slug:slug>/', interview_decline, name="interview_decline"),
	
	]
