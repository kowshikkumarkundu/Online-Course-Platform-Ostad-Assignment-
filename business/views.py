from django.shortcuts import render
from business import models
from django.db.models import Avg, Count
from django.db import connection


def all_queries(request):

    # select_related
    students = models.Student.objects.select_related(
        "user"
    ).prefetch_related(
        "enrollment_set__course"
    )

    # annotate
    courses = models.Course.objects.select_related(
        "instructor"
    ).annotate(
        average_rating=Avg("review__rating"),
        total_enrollments=Count("enrollment")
    )

    # Top 5 highest rated courses
    top_courses = (
        models.Course.objects
        .annotate(
            average_rating=Avg("review__rating")
        )
        .order_by("-average_rating")[:5]
    )

    # Raw SQL
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                student_id,
                COUNT(course_id) AS total_courses
            FROM business_enrollment
            GROUP BY student_id
            HAVING COUNT(course_id) > 3
        """)

        students_more_than_3 = cursor.fetchall()

    return render(
        request,
        "business/queries.html",
        {
            "students": students,
            "courses": courses,
            "top_courses": top_courses,
            "students_more_than_3": students_more_than_3,
        },
    )