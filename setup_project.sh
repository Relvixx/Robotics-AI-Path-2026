#!/usr/bin/env bash
# Create a new project skeleton. Never overwrite an existing destination.
set -euo pipefail

if (( $# > 1 )); then
    echo "Usage: bash setup_project.sh [project-name]" >&2
    exit 2
fi

if (( $# == 1 )); then
    project_name=$1
else
    read -r -p "Enter the project name: " project_name
fi

if [[ ! "$project_name" =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]]; then
    echo "Use a single project name containing letters, digits, underscores or hyphens." >&2
    exit 2
fi

# Plain mkdir fails atomically if the destination already exists.
if ! mkdir -- "$project_name"; then
    echo "Cannot create project; an existing destination was not changed." >&2
    exit 1
fi
mkdir -- "$project_name/src" "$project_name/include" "$project_name/config"
printf '# %s\n\nProject scaffold created on %s.\n' "$project_name" "$(date +%F)" > "$project_name/README.md"
printf "Project '%s' structure created at %s/%s\n" "$project_name" "$PWD" "$project_name"
