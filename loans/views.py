import csv
import pandas as pd
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from Debt_Simulator import settings
from loans.forms import LoanForm
from .models import Loan
from django.db.models import Sum, Avg, Count


# Create your views here.
def loan_list(request):
    loans = Loan.objects.all()
    stats = loans.aggregate(
        total_principal = Sum('principal'),
        average_interest = Avg('interest'),
        active_loans = Count('id')
    )
    context = {
        'loans' : loans,
        'total_principal' : stats['total_principal'] or 0,
        'avg_rate' : stats['average_interest'] or 0,
        'active_loans' : stats['active_loans'] or 0
        }
    # print(getattr(settings, "Currency_options"))
    return render(request, "loans/loan_list.html", context)

def loan_detail(request, pk):
    loan = get_object_or_404(Loan, pk=pk)
    context = {'loan' : loan}
    return render(request, "loans/loan_detail.html", context)

def loan_create(request):
    if request.method == "POST":
        form = LoanForm(request.POST)
        # print("Hello", form.cleaned_data['loan_type'], form.cleaned_data['principal'], form.cleaned_data['interest'], form.cleaned_data['tenure'])
        if form.is_valid():
            loan = form.save(commit=False) 
            # loan.user = request.user
            loan.save()
            return redirect("loans:loan_list")
        else:
            print("Error", form.errors)
            return render(request, "loans/loan_create.html", {'form' : form})
    else:
        form = LoanForm()
        return render(request, "loans/loan_create.html", {'form' : form})

def set_currency(request): 
    code = request.GET.get("code", "").upper()
    next_url = request.GET.get("next") or request.META.get("HTTP_REFERER") or reverse("loans:loan_list")
    currency = dict(getattr(settings, "Currency_options", [("INR", "₹")]))
    if code in currency:
        request.session["currency_code"] = code
    return redirect(next_url)

def loan_update(request, pk):
    loans = Loan.objects.all()
    selected_loan = get_object_or_404(loans, pk=pk)
    print(selected_loan)
    if request.method == "POST":
        form = LoanForm(request.POST, instance=selected_loan)
        if form.is_valid():
            form.save()
            messages.success(request, "Loan Updated Successfully!")
            # loan.user = request.user
            return redirect("loans:loan_list")
        else:
            print("Error", form.errors)
            return render(request, "loans/loan_create.html", {'form' : form})
    else:
        form = LoanForm(instance=selected_loan)
        return render(request, "loans/loan_create.html", {'form' : form, 'loan' : selected_loan, 'mode' : 'Update'})
    
def loan_delete(request, pk):
    loans = Loan.objects.all()
    selected_loan = get_object_or_404(loans, pk=pk)
    selected_loan.delete()
    return redirect('loans:loan_list')

# def amortization_table(principal : float, annual_interest_rate : float, tenure : int, EMI : float):
#     annual_interest_rate = (annual_interest_rate/1200.0)
#     outstanding = principal
#     schedule = []
#     for i in range(1, tenure+1):
#         interest_payment = round(outstanding * annual_interest_rate, 2)
#         principal_payment = round(EMI - interest_payment, 2)
#         outstanding = round(outstanding-principal_payment, 2)
        
#         schedule.append({"Month" : i, "Principal Paid" : principal_payment, "Interest Paid" : interest_payment, "Oustanding Principal" : outstanding})
#         if outstanding < 0:
#             outstanding = 0.0
#             break

#     return schedule

def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attatchment; filename=loans.csv'
    
    writer = csv.writer(response)
    writer.writerow([
        'Serial No.',
        'Loan ID',
        'Loan Type',
        'Principal',
        'Interest Rate',
        'Tenure',
        'EMI'
    ])

    i = 1
    loan_details_csv = Loan.objects.all()
    for loan in loan_details_csv:
        writer.writerow([
            i,
            loan.pk,
            loan.loan_type,
            loan.principal,
            loan.interest,
            loan.tenure,
            loan.emi
        ])

        i += 1

    return response