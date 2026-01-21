# GitHub Setup Guide

## 🚀 Quick Setup

### 1. Initialize Git Repository

```bash
cd /Users/leonb/Projects/Python/practics

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Python interview practice project

- 16 interview problems across 6 categories
- 67 comprehensive tests with 95%+ coverage
- Professional test infrastructure
- CI/CD pipeline with GitHub Actions
- Complete documentation"
```

### 2. Create GitHub Repository

**Option A: Using GitHub CLI (Recommended)**

```bash
# Install GitHub CLI if not already installed
# macOS: brew install gh

# Authenticate
gh auth login

# Create repository
gh repo create practics --public --source=. --remote=origin

# Push code
git push -u origin main
```

**Option B: Using GitHub Web Interface**

1. Go to [github.com/new](https://github.com/new)
2. Repository name: `practics`
3. Description: "Python interview practice with 16 problems and professional test infrastructure"
4. Choose Public or Private
5. **Do NOT** initialize with README (we already have one)
6. Click "Create repository"

Then connect locally:

```bash
# Add remote
git remote add origin https://github.com/YOUR_USERNAME/practics.git

# Push code
git branch -M main
git push -u origin main
```

### 3. Configure GitHub Repository

#### Enable GitHub Actions

1. Go to repository → Settings → Actions → General
2. Allow all actions and reusable workflows
3. Save

#### Add Branch Protection (Optional but Recommended)

1. Go to Settings → Branches
2. Add rule for `main` branch:
   - ✅ Require pull request reviews before merging
   - ✅ Require status checks to pass (select "Tests")
   - ✅ Require branches to be up to date
   - ✅ Include administrators

#### Setup Codecov (Optional)

1. Go to [codecov.io](https://codecov.io)
2. Sign in with GitHub
3. Add repository
4. Copy upload token
5. Add as GitHub secret: `Settings → Secrets → Actions → New secret`
   - Name: `CODECOV_TOKEN`
   - Value: `<your-token>`

### 4. Update README Badges

Edit `README.md` and replace `YOUR_USERNAME` with your GitHub username:

```markdown
[![Tests](https://github.com/YOUR_USERNAME/practics/workflows/Tests/badge.svg)]
[![Coverage](https://codecov.io/gh/YOUR_USERNAME/practics/branch/main/graph/badge.svg)]
```

Commit and push:

```bash
git add README.md
git commit -m "Update README with correct GitHub username"
git push
```

### 5. Verify CI/CD

1. Go to repository → Actions
2. You should see the "Tests" workflow running
3. Wait for it to complete (green checkmark)

## 🔧 Git Workflow

### Daily Development

```bash
# Create feature branch
git checkout -b feature/new-problem

# Make changes
# ... edit files ...

# Stage and commit
git add .
git commit -m "Add new problem: Three Sum"

# Push to GitHub
git push origin feature/new-problem

# Create Pull Request on GitHub
# Merge after tests pass
```

### Useful Git Commands

```bash
# Check status
git status

# View changes
git diff

# View commit history
git log --oneline --graph

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Discard local changes
git checkout -- <file>

# Update from remote
git pull origin main

# Create tag for release
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

## 📊 GitHub Features to Enable

### 1. Issues

Create issue templates in `.github/ISSUE_TEMPLATE/`:

```bash
mkdir -p .github/ISSUE_TEMPLATE
```

**Bug Report Template** (`.github/ISSUE_TEMPLATE/bug_report.md`):
```markdown
---
name: Bug report
about: Create a report to help us improve
---

**Describe the bug**
A clear description of the bug.

**To Reproduce**
Steps to reproduce the behavior.

**Expected behavior**
What you expected to happen.

**Test output**
```
pytest output here
```

**Environment:**
- OS: [e.g. macOS, Linux, Windows]
- Python version: [e.g. 3.11]
```

### 2. Pull Request Template

Create `.github/pull_request_template.md`:

```markdown
## Description
Brief description of changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Checklist
- [ ] Tests pass locally
- [ ] Added tests for new code
- [ ] Updated documentation
- [ ] Code follows style guidelines
- [ ] No new warnings

## Test Results
```
pytest output here
```
```

### 3. GitHub Pages (Optional)

Host documentation:

```bash
# Install mkdocs
pip install mkdocs mkdocs-material

# Create docs
mkdocs new .
mkdocs build

# Deploy to GitHub Pages
mkdocs gh-deploy
```

## 🎯 Best Practices

### Commit Messages

Follow conventional commits:

```bash
# Format: <type>(<scope>): <subject>

git commit -m "feat(arrays): add three sum problem"
git commit -m "fix(tests): correct edge case in two sum"
git commit -m "docs(readme): update installation instructions"
git commit -m "test(dp): add more test cases for coin change"
git commit -m "refactor(trees): simplify traversal logic"
```

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `style`, `chore`

### Branch Naming

```bash
feature/problem-name    # New problems
fix/bug-description     # Bug fixes
docs/update-readme      # Documentation
test/add-coverage       # Test improvements
refactor/cleanup-code   # Refactoring
```

### Release Workflow

```bash
# 1. Update version
# Edit setup.py or __version__.py

# 2. Update CHANGELOG.md
# Document changes

# 3. Commit
git add .
git commit -m "chore: bump version to 1.0.0"

# 4. Create tag
git tag -a v1.0.0 -m "Release 1.0.0"

# 5. Push
git push origin main --tags

# 6. Create GitHub Release
# Go to Releases → Draft new release
```

## 🔐 Security

### Secrets Management

Never commit:
- API keys
- Passwords
- Tokens
- Private keys

Use GitHub Secrets for CI/CD:
- Settings → Secrets → Actions → New secret

### Dependabot

Enable automatic dependency updates:

Create `.github/dependabot.yml`:

```yaml
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10
```

## 📈 Monitoring

### GitHub Insights

- **Pulse**: Recent activity
- **Contributors**: Contribution stats
- **Traffic**: Visitor analytics
- **Commits**: Commit history

### Actions Dashboard

Monitor CI/CD:
- Go to Actions tab
- View workflow runs
- Download artifacts
- Check logs

## 🎓 Next Steps

1. ✅ Push code to GitHub
2. ✅ Verify CI/CD pipeline
3. ✅ Add branch protection
4. ✅ Setup Codecov (optional)
5. ✅ Create first issue
6. ✅ Make first PR
7. ✅ Invite collaborators

## 📚 Resources

- [GitHub Docs](https://docs.github.com)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Codecov](https://docs.codecov.com)

---

**Your project is now enterprise-ready!** 🚀
