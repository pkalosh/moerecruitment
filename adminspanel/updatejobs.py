from applicants.models import ApplicationTrack, Vacancy
from django.http import HttpResponse, HttpResponseRedirect, Http404
from adminspanel.models import ScreeningRemaining, ScreeningTracking
def shortlist_applicant(pk):
    # user = request.user
    # if not user.is_staff:
    #     raise Http404
    cohort = Vacancy.objects.get(id=pk)
    vacancy =Vacancy.objects.get(id=pk)
    context_dict={}
    context_dict['cohort']= cohort

    applicants = ApplicationTrack.objects.filter(vacancy=vacancy)
    for applicant in applicants:
        try:
            apps=ScreeningRemaining.objects.get(applicant=applicant.applicant,vacancy=cohort)
            acc=ApplicationTrack.objects.get(applicant=applicant.applicant, vacancy=cohort)
            if apps.remaining == cohort.screening_panelists:
                total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant.applicant, vacancy=cohort, shortlisted=True).count()
                total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant.applicant, vacancy=cohort, rejected=True).count()
                if total_shortlist_panelists >= cohort.to_shortlist:
                    acc.screened_recommended = True
                    acc.rejected = False
                    acc.pending = False
                elif total_reject_panelists >= cohort.to_reject:
                    acc.rejected = True
                    acc.pending = False
                    acc.screened_recommended = False
                acc.save()
    
        except ScreeningRemaining.DoesNotExist:
            pass
    return HttpResponse('done') 