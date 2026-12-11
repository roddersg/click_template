# Create and Upload to a new git repo

To create a new GitHub repository and push your existing project, initialize Git locally, link the remote, then push. ⁠

1. Login to [Github site](https://www.github.com).<br>
   Click the + icon (top-right) → New repository;<br>
   name it and choose visibility — leave README/.gitignore/license unchecked to avoid conflicts.<br>
   Or choose MIT license.    ⁠
2. `cd` into your **project folder** and run `git init`.
3. Stage and commit: `git add .` then `git commit -m "First commit"`. ⁠
4. Set branch name: `git branch -M main`. ⁠
5. Connect the remote using the repo URL from GitHub.<br>
   `git remote add origin https://github.com/USERNAME/repo.git`
6. Push with `git push -u origin main`.<br>
   You may need to use `--force` for the first time.
 ⁠
Here's the full command sequence:

```bash
git init
git add .
git commit -m "First commit"
git branch -M main
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main   
```

