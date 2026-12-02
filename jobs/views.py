from django.shortcuts import render
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Job
from .serializers import JobSerializer
# Create your views here.
def health_check(request):
    return JsonResponse({
        "status" : "ok",
        "messgae" : "Job Tracker API is running"
    })

@api_view(["GET", "POST"])
def job_list(request):

    if request.method == "GET":
        jobs = Job.objects.all()
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        serializer = JobSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.method == "GET":
        serializer = JobSerializer(job)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = JobSerializer(job, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    elif request.method == "PATCH":
        serializer = JobSerializer(
            job,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    elif request.method == "DELETE":
        job.delete()
        return Response(status=204)