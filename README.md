# Gringotts

This project is a demo app to show a range of DevOps / Security / Infra as Code / automation concepts in a working app.

It's largely based on my opinion and what I think is the best way to do things but I am far from perfect.
Things change, new tools come along, and I update this project when I see a better way to do something!
I welcome Issues and PRs to fix things or employ better techniques.

## Demos

There are a lot of things to demo, I try to list examples here, with links to relevant code snippets.
Examples fall into three main categories;

1. Python development
2. DevOps things - making deployment better / easier
3. Security things - making the app more secure


## About me

Hi 👋 I'm Olly, 
I'm a Cloud Native Engineer working in the DevOps and Security space,
helping organisations secure their data by helping them improve 
processes and infrastructure to be modern, secure and resillient.

I use this project as a "visual aid" for training, examples and talks.
Any contributions, discussions or questions are welcome, I'm always keen to learn new things!

Please raise an issue or PR.


## Development

Before you start with anything - copy `dev.env` to `.env` to set local development environment variables.

This project uses [uv](https://docs.astral.sh/uv/).
Getting started is simple - install `uv` and run `uv sync`.

This will:

* Setup a virtualenv with the correct version, downloading it if necessary.
* Ensure all correct dependencies, including dev dependencies are installed.

Now you can activate the virtualenv as normal with `source .venv/bin/activate` 
or just ask `uv` to run the commands for you with `uv run` e.g. `uv run manage.py runserver` 

### Building Tailwind

This project uses Tailwind.js which re-generates CSS based on the CSS classes used.
This requires you to run a watcher while developing or your CSS may not update.

1. Install [nodejs](https://nodejs.org/en/download)
2. Install Yarn with `npm install yarn`
3. Install dependencies with `yarn install`.
4. Start the watcher `yarn run tailwindcss -i ./tailwind.input.css -o ./static/tailwind.css --watch`

### Upgrading

* Upgrade Python packages with `uv sync --upgrade`.
* Upgrade JavaScript dependencies with `./scripts/updatejs.sh`