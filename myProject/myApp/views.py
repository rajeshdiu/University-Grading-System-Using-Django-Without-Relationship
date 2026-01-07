from django.shortcuts import render
from .models import SGPARecord


def get_grade(marks):
    if marks >= 80: 
        return "A+", 4.00
    elif marks >= 75: 
        return "A", 3.75
    elif marks >= 70: 
        return "A-", 3.50
    elif marks >= 65: 
        return "B+", 3.25
    elif marks >= 60: 
        return "B", 3.00
    elif marks >= 55: 
        return "B-", 2.75
    elif marks >= 50: 
        return "C+", 2.50
    elif marks >= 45: 
        return "C", 2.25
    elif marks >= 40: 
        return "D", 2.00
    else: 
        return "F", 0.00

def sgpa_calculator(request):
    if request.method == "POST":
        student_name = request.POST.get("student_name")
        department = request.POST.get("department")
        roll_no = request.POST.get("roll_no")
        semester = request.POST.get("semester")
        student_image = request.FILES.get("Image")  

        subjects = request.POST.getlist("subject")
        marks_list = request.POST.getlist("marks")
        credits = request.POST.getlist("credit")

        records = []
        total_credits = 0
        total_points = 0

        for i in range(len(subjects)):
            marks = int(marks_list[i])
            credit = float(credits[i])
            grade, gp = get_grade(marks)
            cgp = credit * gp

            total_credits += credit
            total_points += cgp

            record = SGPARecord.objects.create(
                student_name=student_name,
                department=department,
                roll_no=roll_no,
                semester=semester,
                subject=subjects[i],
                marks=marks,
                credit=credit,
                grade=grade,
                grade_point=gp,
                credit_grade_point=cgp,
                Student_Image=student_image,
            )
            records.append(record)

        sgpa = round(total_points / total_credits, 2)

        return render(request, "marksheet.html", {
            "student_name": student_name,
            "department": department,
            "roll_no": roll_no,
            "semester": semester,
            "records": records,
            "sgpa": sgpa,
            "student_image": student_image,  
        })

    return render(request, "index.html")
