"""Phase 06 verifier: local checks; never creates cloud resources."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
STACK = ROOT / "docker/practice/10_task_api_stack"
TF = ROOT / "terraform/local_reference"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--docker-config",action="store_true")
    parser.add_argument("--terraform",action="store_true")
    parser.add_argument("--sdk",action="store_true")
    args = parser.parse_args()
    passed = failed = skipped = 0

    def check(label, operation):
        nonlocal passed,failed
        try:
            operation()
        except Exception as error:
            print(f"[FAIL] {label}: {error}")
            failed += 1
        else:
            print(f"[PASS] {label}")
            passed += 1

    def run(command, cwd=ROOT, env=None, timeout=60):
        result = subprocess.run(command,cwd=cwd,env=env,capture_output=True,
                                text=True,timeout=timeout)
        if result.returncode:
            raise RuntimeError(result.stdout+"\n"+result.stderr)
        if result.stdout.strip():
            print(result.stdout.strip())

    python = sys.executable
    scripts = [STACK/"start.py",ROOT/"networking/02_loopback_and_cidr.py",
               ROOT/"observability/01_metrics_and_alerts.py",
               ROOT/"aws/18_sdk_stub/01_s3_stub.py"]

    def syntax():
        for path in scripts:
            compile(path.read_text(encoding="utf-8"),str(path),"exec")

    def layout():
        repo = ROOT.parent
        for path in (STACK/"Dockerfile",STACK/"Dockerfile.dockerignore",
                     STACK/"compose.yml",STACK/"requirements.txt",
                     TF/"main.tf",TF/"modules/service/main.tf",
                     ROOT/"kubernetes/local_reference/deployment.yml",
                     ROOT/"ci/container-build.example.yml"):
            assert path.is_file(), path
        for line in (STACK/"Dockerfile").read_text().splitlines():
            if line.startswith("COPY ") and not line.startswith("COPY --from"):
                source = line.split()[1]
                assert (repo/source).exists(), source
        assert (repo/"05_application_development/fastapi/task_api/migrations/versions/0001_initial.py").is_file()
        compose = (STACK/"compose.yml").read_text()
        assert "service_healthy" in compose and "127.0.0.1:" in compose
        assert "task_data:" in compose and "read_only: true" in compose
        manifest = (ROOT/"kubernetes/local_reference/deployment.yml").read_text()
        assert "kind: Deployment" in manifest and "type: ClusterIP" in manifest
        assert "readinessProbe:" in manifest and "runAsNonRoot: true" in manifest

    def compose_config():
        env = {k:v for k,v in os.environ.items() if not k.startswith("COMPOSE_")}
        env.update(MPYTHON_DB_PASSWORD="synthetic-config-only",
                   MPYTHON_SIGNING_SECRET="synthetic-config-only-not-a-real-secret",
                   MPYTHON_API_PORT="18080",COMPOSE_PROJECT_NAME="mpython-config-check")
        run(["docker","compose","-f","compose.yml","config","--quiet"],cwd=STACK,env=env)

    def terraform():
        with TemporaryDirectory(prefix="mpython-tf-") as folder:
            dest = Path(folder)/"lab"
            shutil.copytree(TF,dest,ignore=shutil.ignore_patterns(
                ".terraform","*.tfstate","*.tfstate.*","*.tfplan",".terraform.lock.hcl"))
            env = {k:v for k,v in os.environ.items() if not k.startswith("TF_")}
            env["TF_IN_AUTOMATION"]="1"
            env["TF_CLI_CONFIG_FILE"]=os.devnull
            env["CHECKPOINT_DISABLE"]="1"
            for command in (["init","-backend=false","-input=false"],
                            ["fmt","-check","-recursive"],["validate"],
                            ["plan","-input=false","-no-color"]):
                run(["terraform",*command],cwd=dest,env=env,timeout=90)

    check("New Python syntax",syntax)
    check("Reference layout and Docker COPY sources",layout)
    check("Temporary shell lab",lambda:run(["bash",str(ROOT/"linux/02_shell_lab.sh")]))
    check("Loopback TCP and CIDR",lambda:run([python,"-B",str(scripts[1])]))
    check("Synthetic metrics",lambda:run([python,"-B",str(scripts[2])]))
    for enabled,label,operation in (
        (args.docker_config,"Docker Compose config only",compose_config),
        (args.terraform,"Terraform local init/fmt/validate/plan",terraform),
        (args.sdk,"AWS SDK stub",lambda:run([python,"-B",str(scripts[3])])),
    ):
        if enabled:
            check(label,operation)
        else:
            print(f"[SKIP] {label} (optional flag)")
            skipped += 1
    print("[SKIP] Live Docker stack, Kubernetes, AWS and hosted CI (manual only)")
    skipped += 1
    print(f"SUMMARY: PASS={passed} FAIL={failed} SKIP={skipped}")
    return int(failed != 0)

if __name__ == "__main__":
    raise SystemExit(main())
