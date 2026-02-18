---
name: codebase-summarize
description: Summarize the codebase by mapping allowed directories, building a file tree, and summarizing each page
---

# Codebase Summarization Skill

This skill summarizes the repository by identifying allowed directories, mapping structure, building a file tree, and summarizing each page or module. Avoid install or dev commands.

## When to Use This Skill

Use this skill when you need to:

- Understand the overall structure of a codebase
- Produce a high-level summary of files, pages, or modules
- Document what each page or main file does

## Summarization Process

### Step 1: Find Allowed Directories

1. Identify the allowed root(s) from the workspace context.
2. Confirm which directories are in scope for summarization.

### Step 2: Find Allowed Directory Structure

1. List top-level folders and key subfolders.
2. Note which folders are apps, packages, or utilities.

### Step 3: Create a File Tree

1. Build a concise tree view of relevant directories.
2. Limit depth to keep the tree readable.

### Step 4: Summarize Each Page

1. Identify page-level or entry files first.
2. Summarize each page or main module in 2-4 bullet points.
3. Call out key components, data flow, and dependencies.

## Output Expectations

- Provide the file tree.
- Summarize each page or main module.
- Highlight important patterns or shared utilities.
