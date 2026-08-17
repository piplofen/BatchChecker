from django.http import HttpResponse
from django.shortcuts import render

def main(requests):
    context={"title": "Batch Checker"}

    return render(requests, "core/core.html", context=context)