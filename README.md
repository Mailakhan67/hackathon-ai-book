# AI/Spec-Driven Book Creation Project

Welcome to the AI/Spec-Driven Book Creation project! This repository houses the development of the "Physical AI & Humanoid Robotics Book" using a spec-driven workflow, Docusaurus, and AI assistance.

## Project Constitution

The foundational principles and guidelines for this project are documented in the [Project Constitution](.specify/memory/constitution.md). It outlines core principles, development guidelines, quality standards, and governance.

## Book Content

The generated book content and Docusaurus site can be found in the `my-website/` directory.

## Getting Started

## Getting Started

To build and deploy the book, navigate to the `my-website/` directory and use the following commands:

### Build the book locally

```bash
cd my-website
npm install
npm run build
```

The generated static files will be in the `my-website/build` directory.

### Serve the book locally

```bash
cd my-website
npm run serve
```

This will serve the compiled book on your local machine, typically at `http://localhost:3000`.

### Deploy to GitHub Pages

First, ensure your `my-website/docusaurus.config.ts` has the correct `url` and `baseUrl` configured for your GitHub Pages setup. Replace `your-github-username` with your actual GitHub username in `docusaurus.config.ts`.

Then, from the `my-website/` directory:

```bash
npm run deploy
```

This command will build your site and push the generated `build` directory to the `gh-pages` branch of your GitHub repository.

More detailed instructions will be added here soon.
