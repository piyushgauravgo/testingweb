from django.shortcuts import render
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# Create your views here.


def index(request):
    return render(request, "index.html")

def feedback_support(request):
    if request.method == "POST":
        name = request.POST.get("name")
        dept = request.POST.get("dept")
        email = request.POST.get("email")
        issue_type = request.POST.get("issue_type")
        message = request.POST.get("message")

        scope = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]

        creds = Credentials.from_service_account_file(
            "credentials.json",
            scopes=scope
        )

        client = gspread.authorize(creds)

        sheet = client.open("GauravGo_Support").sheet1

        sheet.append_row([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            name,
            dept,
            email,
            issue_type,
            message
        ])

        return render(request, "feedback_support.html", {"success": True})

    return render(request, "feedback_support.html") 
