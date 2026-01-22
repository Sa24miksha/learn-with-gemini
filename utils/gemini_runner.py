import subprocess
import shutil

def run_gemini(prompt: str) -> str:
    """
    Runs Gemini CLI safely by resolving its full path.
    """

    gemini_path = shutil.which("gemini")

    if not gemini_path:
        return "❌ Gemini CLI not found. Please ensure it is installed and added to PATH."

    result = subprocess.run(
        [gemini_path, "generate"],
        input=prompt,
        text=True,
        capture_output=True,
        shell=True   # IMPORTANT for Windows
    )

    if result.returncode != 0:
        return f"Error: {result.stderr}"

    return result.stdout
