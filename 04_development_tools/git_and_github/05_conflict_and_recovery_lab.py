"""Practice conflict resolution, cherry-pick, reflog and ignore rules.

All writes occur in a new disposable Git repository. The lab intentionally
creates a merge conflict and resolves it. No real repository is changed.
"""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def main():
    with TemporaryDirectory(prefix="mpython-recovery-") as directory:
        repo = Path(directory)
        env = {k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
        env.update({"GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull,
                    "GIT_TERMINAL_PROMPT":"0","GIT_EDITOR":"true"})
        def run(*args, check=True):
            return subprocess.run(["git",*args],cwd=repo,env=env,check=check,
                                  capture_output=True,text=True,timeout=20)
        def git(*args):
            return run(*args).stdout.strip()
        def commit(name,content,message):
            (repo/name).write_text(content,encoding="utf-8")
            git("add",name)
            git("commit","-m",message)
        git("init","-b","main")
        git("config","user.name","MPython Lab")
        git("config","user.email","lab@example.invalid")
        git("config","commit.gpgsign","false")
        commit("value.txt","base\n","Base")
        git("switch","-c","feature")
        commit("value.txt","feature\n","Feature")
        git("switch","main")
        commit("value.txt","main\n","Main")
        result = run("merge","feature",check=False)
        assert result.returncode != 0
        assert "UU value.txt" in git("status","--porcelain")
        # Choose a deliberate resolution, not just one entire side.
        (repo/"value.txt").write_text("main + feature\n",encoding="utf-8")
        git("add","value.txt")
        git("commit","-m","Resolve merge")
        assert not git("status","--porcelain")
        git("switch","-c","other")
        commit("extra.txt","extra\n","Extra")
        selected = git("rev-parse","HEAD")
        git("switch","main")
        git("cherry-pick",selected)
        assert (repo/"extra.txt").read_text() == "extra\n"
        # Soft reset only on this temporary private branch; preserve the
        # previous commit with a backup ref and verify index contents.
        git("switch","-c","private")
        commit("draft.txt","draft\n","Draft")
        saved = git("rev-parse","HEAD")
        git("branch","backup-draft",saved)
        git("reset","--soft","HEAD~1")
        assert "A  draft.txt" in git("status","--porcelain")
        assert saved == git("rev-parse","backup-draft")
        assert "reset: moving to" in git("reflog")
        git("commit","-m","Recommit draft")
        commit(".gitignore","*.tmp\n","Ignore temporary files")
        (repo/"sample.tmp").write_text("ignored",encoding="utf-8")
        assert git("check-ignore","sample.tmp") == "sample.tmp"
        assert not git("status","--porcelain")
    print("Git conflicts and recovery: checks passed")

if __name__ == "__main__":
    main()
