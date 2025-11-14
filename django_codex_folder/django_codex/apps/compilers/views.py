import logging
from django.shortcuts import render
from django.http import JsonResponse
from .utils import run_python_code
from .utils_django import run_django_code_safe

logger = logging.getLogger('compilers')  # use the logger we defined

def index(request):
    return render(request, "compilers/index.html")

def run_code(request):
    logger.info("run_code endpoint hit")
    if request.method == "POST":
        code = request.POST.get("code", "")
        logger.debug(f"Code received:\n{code}")

        if not code.strip():
            logger.warning("No code provided")
            return JsonResponse({"success": False, "output": "No code provided."})

        success, output = run_python_code(code)
        logger.info(f"Execution success: {success}")
        logger.debug(f"Output:\n{output}")

        return JsonResponse({"success": success, "output": output})

    logger.warning("Invalid request method")
    return JsonResponse({"success": False, "output": "Invalid request."})

def index_django(request):
    return render(request, "compilers/index_django.html")

def run_code_django(request):
    logger.info("run_code_django endpoint hit")
    
    if request.method == "POST":
        code = request.POST.get("code", "")
        if not code.strip():
            return JsonResponse({"success": False, "output": "No code provided."})

        success, output = run_django_code_safe(code, request)
        return JsonResponse({"success": success, "output": output})

    return JsonResponse({"success": False, "output": "Invalid request."})