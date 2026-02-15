# Dev Container for my-python-app

This folder contains the VS Code Dev Container configuration. It uses the repository `Dockerfile` at the project root.

Quick start:

1. In VS Code, choose **Remote-Containers: Reopen in Container**.
2. The container will build using `../Dockerfile` and run `postCreateCommand` to install Python dependencies (if `requirements.txt` exists).

Notes:
- Recommended extensions: Python and Pylance are already specified in `devcontainer.json`.
- If your app listens on a different port, update `forwardPorts` in `devcontainer.json`.
