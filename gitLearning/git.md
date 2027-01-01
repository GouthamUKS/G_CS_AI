# Git

git is a version control system

Some major git commands are

```

git init

```

to clone a new repository 

```

git clone -b <branch> <github url>

```

to check what files are not committed
```
git status
```
- Problem 0

need to specify how to reconcile divergent branches

what happened:
    pushed a commit to learning1 branch and merged it with master
    added another block of code to learning1
    git blocked the push of new commit since local branch divered from remote branch
Solution
```
git checkout master
git pull origin master
git checkout learning1
git push
```

always pull from remote before writing a new block of code locally

