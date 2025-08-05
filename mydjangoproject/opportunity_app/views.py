from django.shortcuts import render,get_object_or_404
from .models import Opportunity
from datetime import date

def opportunity_list(request):
    query = request.GET.get('q')
    sort = request.GET.get('sort')

    opportunities = Opportunity.objects.all()

    if query:
        opportunities = opportunities.filter(title__icontains=query)

    if sort == 'deadline':
        opportunities = opportunities.order_by('deadline')
    else:
        opportunities = opportunities.order_by('-created_on')

    return render(request,'opportunity_app/opportunity_list.html',{
        'opportunities': opportunities,
        'today': date.today()
    })

def opportunity_detail(request,id):
    opportunity = get_object_or_404(Opportunity,pk=id)
    return render(request,'opportunity_app/opportunity_detail.html',{
        'opportunity': opportunity,
        'today': date.today()
    })