"""Real Git practice in a disposable repository.

Uses only git and the standard library. No network, global config
changes, credentials, push or changes to the user's existing repo.
Demonstrates refs, stash, rebase, revert, tags and linked worktrees.
"""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def main():
    with TemporaryDirectory(prefix="mpython-git-") as directory:
        root = Path(directory)
        repo = root / "repo"
        repo.mkdir()
        # Avoid inheriting an outer repository's Git environment.
        env = {key:value for key,value in os.environ.items() if not key.startswith("GIT_")}
        env.update({"GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull,
                    "GIT_TERMINAL_PROMPT":"0","GIT_EDITOR":"true"})
        def git(*args, cwd=repo):
            result = subprocess.run(["git",*args],cwd=cwd,env=env,
                                    check=True,capture_output=True,text=True,timeout=20)
            return result.stdout.strip()
        def write(name,content):
            (repo/name).write_text(content,encoding="utf-8")
        def commit(name,message):
            git("add",name)
            git("commit","-m",message)
        git("init","-b","main")
        git("config","user.name","MPython Lab")
        git("config","user.email","lab@example.invalid")
        git("config","commit.gpgsign","false")
        write("base.txt","base\n")
        commit("base.txt","Base")
        original = git("rev-parse","HEAD")
        git("switch","-c","feature")
        write("feature.txt","feature\n")
        commit("feature.txt","Feature")
        write("feature.txt","unfinished\n")
        git("stash","push","-m","temporary work")
        assert (repo/"feature.txt").read_text() == "feature\n"
        git("stash","pop")
        assert (repo/"feature.txt").read_text() == "unfinished\n"
        git("restore","feature.txt")
        git("switch","main")
        write("main.txt","main\n")
        commit("main.txt","Main update")
        git("switch","feature")
        git("rebase","main")
        git("switch","main")
        git("merge","--ff-only","feature")
        assert (repo/"feature.txt").exists() and (repo/"main.txt").exists()
        feature_commit = git("rev-parse","HEAD")
        git("revert","--no-edit",feature_commit)
        assert not (repo/"feature.txt").exists()
        git("tag","-a","v0.1.0","-m","Local lab tag")
        assert git("tag","--list") == "v0.1.0"
        worktree = root/"check"
        git("worktree","add","--detach",str(worktree),original)
        assert (worktree/"base.txt").exists() and not (worktree/"main.txt").exists()
        assert git("rev-parse","HEAD",cwd=worktree) == original
        git("worktree","remove",str(worktree))
        assert not git("status","--porcelain")
        print("Isolated Git workflow: checks passed")

if __name__ == "__main__":
    main()
