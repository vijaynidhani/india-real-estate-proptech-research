#!/usr/bin/env python3
"""
GitHub Push Helper for Market Intelligence Reports

Pushes generated reports to a GitHub repository.
Requires: git configured with credentials (SSH key or PAT)

Usage:
    python push_to_github.py --repo market-intelligence --branch main --report panchkula-report.md
    python push_to_github.py --repo market-intelligence --branch main --all-reports
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path
from datetime import datetime


def run_cmd(cmd, cwd=None, check=True):
    """Run shell command and return (success, stdout, stderr)"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True, check=check)
        return True, result.stdout.strip(), result.stderr.strip()
    except subprocess.CalledProcessError as e:
        return False, e.stdout.strip() if e.stdout else "", e.stderr.strip() if e.stderr else ""


def check_git_repo(path):
    """Check if path is a git repository"""
    success, _, _ = run_cmd("git rev-parse --git-dir", cwd=path, check=False)
    return success


def init_git_repo(path):
    """Initialize git repository"""
    success, out, err = run_cmd("git init", cwd=path)
    if not success:
        return False, err
    # Set default branch to main
    run_cmd("git branch -M main", cwd=path, check=False)
    return True, "Initialized git repository"


def setup_remote(path, repo_url):
    """Add or update git remote"""
    # Check if origin exists
    success, out, _ = run_cmd("git remote get-url origin", cwd=path, check=False)
    if success:
        run_cmd(f"git remote set-url origin {repo_url}", cwd=path)
        return True, f"Updated remote to {repo_url}"
    else:
        success, out, err = run_cmd(f"git remote add origin {repo_url}", cwd=path)
        if success:
            return True, f"Added remote {repo_url}"
        return False, err


def commit_and_push(path, branch, message, files=None):
    """Stage, commit, and push changes"""
    # Stage files
    if files:
        for f in files:
            run_cmd(f"git add {f}", cwd=path)
    else:
        run_cmd("git add .", cwd=path)

    # Check if there are changes to commit
    success, out, _ = run_cmd("git diff --cached --quiet", cwd=path, check=False)
    if success:
        return False, "No changes to commit"

    # Commit
    success, out, err = run_cmd(f'git commit -m "{message}"', cwd=path)
    if not success:
        return False, err

    # Push
    success, out, err = run_cmd(f"git push -u origin {branch}", cwd=path)
    if not success:
        # Try force push if needed (e.g., first push)
        if "rejected" in err or "non-fast-forward" in err:
            print("Push rejected, trying force push...", file=sys.stderr)
            success, out, err = run_cmd(f"git push -u origin {branch} --force", cwd=path)
            if not success:
                return False, err
        else:
            return False, err

    return True, f"Pushed to {branch}"


def generate_github_url(repo_name, owner=None, use_ssh=False):
    """Generate GitHub repository URL"""
    if owner:
        if use_ssh:
            return f"git@github.com:{owner}/{repo_name}.git"
        else:
            return f"https://github.com/{owner}/{repo_name}.git"
    else:
        # Try to get from git config
        success, out, _ = run_cmd("git config --get user.name", check=False)
        username = out if success else "user"
        if use_ssh:
            return f"git@github.com:{username}/{repo_name}.git"
        else:
            return f"https://github.com/{username}/{repo_name}.git"


def main():
    parser = argparse.ArgumentParser(
        description="Push market intelligence reports to GitHub",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Push single report
  python push_to_github.py --repo market-intelligence --report panchkula-report.md

  # Push all reports in skill directory
  python push_to_github.py --repo market-intelligence --all-reports

  # With custom owner and branch
  python push_to_github.py --repo market-intelligence --owner myusername --branch main --all-reports

  # Use SSH (requires SSH key setup)
  python push_to_github.py --repo market-intelligence --ssh --all-reports

Setup:
  1. Create GitHub repo: gh repo create market-intelligence --public
  2. Configure git: git config user.name "Your Name" && git config user.email "you@example.com"
  3. For HTTPS: gh auth login (or use PAT)
  4. For SSH: Add SSH key to GitHub account
        """
    )

    parser.add_argument("--repo", required=True, help="Repository name (e.g., market-intelligence)")
    parser.add_argument("--owner", help="GitHub owner/username (defaults to git config user.name)")
    parser.add_argument("--branch", default="main", help="Branch to push to (default: main)")
    parser.add_argument("--report", help="Specific report file to push (relative to skill dir)")
    parser.add_argument("--all-reports", action="store_true", help="Push all .md reports in skill directory")
    parser.add_argument("--ssh", action="store_true", help="Use SSH URL (requires SSH key setup)")
    parser.add_argument("--skill-dir", help="Skill directory (default: auto-detect)")
    parser.add_argument("--message", help="Commit message (default: auto-generated)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be done without pushing")

    args = parser.parse_args()

    # Determine skill directory
    if args.skill_dir:
        skill_dir = Path(args.skill_dir).resolve()
    else:
        # Auto-detect from script location
        skill_dir = Path(__file__).parent.parent.resolve()

    if not skill_dir.exists():
        print(f"Error: Skill directory not found: {skill_dir}", file=sys.stderr)
        sys.exit(1)

    print(f"Skill directory: {skill_dir}")

    # Determine files to push
    files_to_push = []
    if args.report:
        report_path = skill_dir / args.report
        if not report_path.exists():
            print(f"Error: Report not found: {report_path}", file=sys.stderr)
            sys.exit(1)
        files_to_push = [args.report]
        print(f"Pushing single report: {args.report}")
    elif args.all_reports:
        # Find all .md files in skill directory (excluding README, etc.)
        md_files = list(skill_dir.glob("*.md")) + list(skill_dir.glob("**/*.md"))
        # Filter out template files and skill docs
        exclude_patterns = ["template", "README", "SKILL.md", "CHANGELOG"]
        files_to_push = [
            str(f.relative_to(skill_dir)) for f in md_files
            if not any(p in str(f) for p in exclude_patterns)
        ]
        print(f"Pushing {len(files_to_push)} reports: {', '.join(files_to_push[:5])}{'...' if len(files_to_push) > 5 else ''}")
    else:
        parser.error("Either --report or --all-reports required")

    # Generate repo URL
    repo_url = generate_github_url(args.repo, args.owner, args.ssh)
    print(f"Repository URL: {repo_url}")

    # Check/initialize git repo
    if not check_git_repo(skill_dir):
        print("Initializing git repository...")
        if not args.dry_run:
            success, msg = init_git_repo(skill_dir)
            if not success:
                print(f"Error: {msg}", file=sys.stderr)
                sys.exit(1)
            print(msg)

    # Setup remote
    print("Configuring remote...")
    if not args.dry_run:
        success, msg = setup_remote(skill_dir, repo_url)
        if not success:
            print(f"Error: {msg}", file=sys.stderr)
            sys.exit(1)
        print(msg)

    # Generate commit message
    if args.message:
        commit_msg = args.message
    else:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        if args.report:
            commit_msg = f"Update {args.report} - {timestamp}"
        else:
            commit_msg = f"Update market intelligence reports - {timestamp} ({len(files_to_push)} files)"

    print(f"Commit message: {commit_msg}")

    if args.dry_run:
        print("\n[DRY RUN] Would execute:")
        print(f"  cd {skill_dir}")
        print(f"  git add {' '.join(files_to_push)}")
        print(f'  git commit -m "{commit_msg}"')
        print(f"  git push -u origin {args.branch}")
        return

    # Commit and push
    print("Committing and pushing...")
    success, msg = commit_and_push(skill_dir, args.branch, commit_msg, files_to_push)
    if success:
        print(f"✅ {msg}")
        print(f"🔗 View at: https://github.com/{args.owner or 'USER'}/{args.repo}")
    else:
        print(f"❌ Error: {msg}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()