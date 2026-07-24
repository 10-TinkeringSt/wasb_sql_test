import subprocess

CONTAINER = "sexi-silverbullet"


def run_sql(query: str) -> str:
    result = subprocess.run(
        [
            "docker", "exec", CONTAINER, "trino",
            "--execute", query,
            "--output-format", "CSV_UNQUOTED",
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"query failed: {result.stderr}"
    return result.stdout.strip()
