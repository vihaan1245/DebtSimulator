from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

# Create your models here.
class Loan(models.Model):
    STATUS_CHOICES = [("active", "Active"), ("closed", "Closed"), ("delinquent", "Delinquent")] 
    LOAN_TYPES = [("home", "Home Loan"), ("car", "Car Loan"), ("student", "Student Loan"), 
    ("personal", "Personal Loan"), ("credit", "Credit-Card Loan"), ("other", "Other Loan")]
    #STATUS_CHOICES, The first element of each tuple is the ID and second element is the value
    status = models.CharField(max_length=20,choices=STATUS_CHOICES, default="active", help_text="Select the current status of the loan (e.g., active, closed, Delinquent)")
    loan_type = models.CharField(max_length=60, choices=LOAN_TYPES, default="home", help_text="Choose the type of loan such as home, student or personal")
    # repaymentPreference = models.CharField(max_length=60, choices=OUTPUT_TYPE, default="emi", help_text="Choose how you'd like to calculate repayment — by EMI amount or desired payoff duration.")
    #Household Income (Extra income)
    # household_income = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, help_text="This includes any income you make each month after taxes (your paycheck, your side hustle—it all counts).")
    principal = models.DecimalField(max_digits=12, decimal_places=2)
    interest = models.DecimalField(max_digits=5, decimal_places=2)
    # EMI = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    tenure = models.IntegerField()
    #extra info is only for the user
    extra_info = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_updated_at = models.DateTimeField(auto_now_add=True)
    start_date = models.DateTimeField(null=True)
    # user = models.ForeignKey(User, on_delete=models.CASCADE)
    @property
    def emi(self) -> float:
        try:
            p = float(self.principal)
            r = float(self.interest)
            t = int(self.tenure or 0)
        except Exception as e:
            return 0.0
        
        if t <= 0:
            return 0.0
        
        r = r/1200.0

        if r==0.0:
            return round(p/t, 2)
        
        try:
            val = (p * r * pow(1+r,t))/(pow(1+r,t) - 1)
            return round(val,2)
        except Exception as e:
            return 0.0
        


    class Meta:
        #start_date = ascending and -start_date = descending
        ordering = ['-start_date', 'loan_type']
        verbose_name = "Loan"
        verbose_name_plural = "Loans"

    def __str__(self):
        return f"Loan Type : {self.get_loan_type_display()} - Principal : {self.principal} - Interest : {self.interest} - Tenure : {self.tenure}"
        
        # def get_absolute_url(self):
        #     return reverse('loans:loan_detail', args=[str(self.id)])

