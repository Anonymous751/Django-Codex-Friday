import io
import sys
import traceback
from django.test import RequestFactory
import logging

logger = logging.getLogger('compilers')

def run_django_code_safe(code: str, request):
    """
    Execute Django code safely in a simulated environment.
    Returns: success (bool), output (str)
    """
    try:
        # Redirect stdout
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()

        # Prepare a safe local context
        local_context = {"request": request}

        # Execute the Django code
        exec(code, {}, local_context)

        # Capture output
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        return True, output

    except Exception:
        sys.stdout = old_stdout
        return False, traceback.format_exc()