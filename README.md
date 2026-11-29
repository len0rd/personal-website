Its a website! Sphinx + ablog

## Run locally

Requires [uv](https://docs.astral.sh/uv/).

1. Create the venv and install dependencies: `uv sync`
2. Serve a live-reloading version of the site: `uv run serve.py`
   - opens http://127.0.0.1:8000 and rebuilds/refreshes the page whenever you save a file
   - extra args pass through to `sphinx-autobuild`, e.g. `uv run serve.py --port 9000`

To do a one-off full build into `_website/`: `uv run ablog build`

## Build the production docker image

`docker build -t leo_website:latest .`

The site is rendered during the image build (dependencies pinned by `uv.lock`), and the final image
only contains the static html plus a python http server on port 8090.
Make sure the `extern/rail_diagram` submodule is checked out before building.

## Run the production container

`docker run --rm -td -p 9999:8090 --name=leo_website leo_website:latest`

## Colors of the rainbow

(just a quick refernce for the color swatch of the rainbow in the old main image)

\#F6E73C

\#F8BA4B

\#5AB2DA

\#F591AB

\#865897

\#06061D
