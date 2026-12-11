#!/usr/bin/env bash
set -euo pipefail

REPO_NAME="carye-mushroom-justice-2026"
GH_OWNER="bsdkijc-dev"

echo "==> Initializing Git repository..."
git init -b main
git config user.name "Cecep Mustafa"
git config user.email "cecepmustafa97@gmail.com"
git add .
git commit -m "Initial release: CARYE Micro-Agent 70 v1.0 toolkit and Phase 1-2 pilot data"

echo "==> Creating GitHub repository and pushing..."
gh repo create "${GH_OWNER}/${REPO_NAME}" --public --source=. --remote=origin --push

echo "==> Enabling GitHub Pages on main branch..."
gh api -X POST "repos/${GH_OWNER}/${REPO_NAME}/pages" -f "source[branch]=main" -f "source[path]=/" || true

echo "==> Creating new Kaggle dataset..."
kaggle datasets create -p kaggle --dir-mode zip

echo "==> Done!"
echo "GitHub: https://github.com/${GH_OWNER}/${REPO_NAME}"
echo "Pages:  https://${GH_OWNER}.github.io/${REPO_NAME}/"
echo "Kaggle: https://www.kaggle.com/datasets/judicialcollege/${REPO_NAME}"
