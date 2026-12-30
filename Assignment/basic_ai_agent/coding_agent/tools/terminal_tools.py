import subprocess

def run_terminal_cmd(command: list[str], timeout: int = 30) -> dict:
        """Executes a terminal command safely and returns structured output for an AI."""
        try: 
            result = subprocess.run(
                command,
                capture_output=True,  # Captures stdout and stderr
                text=True,            # Returns strings instead of raw bytes
                timeout=timeout,      # Prevents infinite hangs
                check=False           # Prevents raising an exception on non-zero exit codes
            )

            return {
                "returncode": result.returncode,
                "stdout": result.stdout.strip(),
                "stderr": result.stderr.strip(),
            }
        
        except subprocess.TimeoutExpired:
            return {"returncode": -1, "stdout": "", "stderr": f"Command timed out after {timeout}s"}
        except FileNotFoundError:
            return {"returncode": -1, "stdout": "", "stderr": f"Command not found: {command[0]}"}

output = run_terminal_cmd(["ls", "-la"])
print(output)
