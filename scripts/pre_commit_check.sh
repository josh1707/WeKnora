#!/bin/bash
# Pre-commit checks
set -e

echo "Running pre-commit checks..."

# 1. Check if app directory exists
if [ ! -d "app" ]; then
    echo "Error: app directory not found!"
    exit 1
fi

# 2. Check if main.py exists
if [ ! -f "app/main.py" ]; then
    echo "Error: app/main.py not found!"
    exit 1
fi

# 3. Check requirements.txt
if [ ! -f "app/requirements.txt" ]; then
    echo "Error: app/requirements.txt not found!"
    exit 1
fi

# 4. Try to install dependencies (dry run or check syntax)
# Since we are in a sandbox without internet, we might skip actual installation if pip is not available or restricted.
# But we can check python syntax.

echo "Checking Python syntax..."
python3 -m py_compile app/main.py app/core/config.py app/db/session.py
echo "Syntax check passed."

echo "Pre-commit checks completed successfully."
