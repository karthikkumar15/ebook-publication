import subprocess

COMMANDS = [
    ["python3", "scripts/verify/check_repo_layout.py"],
    ["python3", "scripts/verify/check_config_roundtrip.py"],
    ["python3", "scripts/verify/check_plugin_setup.py"],
    ["python3", "scripts/verify/check_generator_entrypoints.py"],
    ["python3", "scripts/verify/check_starter_site_layout.py"],
    ["python3", "scripts/verify/check_adapters.py"],
    ["python3", "scripts/verify/check_examples.py"],
    ["python3", "scripts/verify/check_verify_runner.py"],
]

for command in COMMANDS:
    subprocess.run(command, check=True)

print("All verification checks passed.")
