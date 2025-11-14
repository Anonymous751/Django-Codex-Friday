import subprocess
import sys
import tempfile
import logging

logger = logging.getLogger('compilers')

def run_python_code(code: str, timeout=5):
    try:
        logger.debug(f"Running code:\n{code}")

        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as temp_file:
            temp_file.write(code)
            temp_file_path = temp_file.name
            logger.debug(f"Temp file path: {temp_file_path}")

        result = subprocess.run(
            [sys.executable, temp_file_path],
            capture_output=True,
            text=True,
            timeout=timeout
        )

        logger.debug(f"Return code: {result.returncode}")
        logger.debug(f"stdout: {result.stdout}")
        logger.debug(f"stderr: {result.stderr}")

        if result.returncode == 0:
            return True, result.stdout
        return False, result.stderr

    except subprocess.TimeoutExpired:
        logger.error("Code execution timed out!")
        return False, "Error: Code execution timed out!"
    except Exception as e:
        logger.exception("Error running code")
        return False, f"Error: {str(e)}"