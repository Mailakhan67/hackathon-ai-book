# Book Content Style Guide

This style guide provides common formatting and code style guidelines for all content within the "Physical AI & Humanoid Robotics Book." Adhering to these guidelines ensures consistency, clarity, and readability across all chapters.

## I. Markdown Formatting

### Headings
*   **Chapter Titles**: Use H1 (`# Chapter Title`) for the main chapter title.
*   **Sections**: Use H2 (`## Section Title`) for primary sections within a chapter.
*   **Subsections**: Use H3 (`### Subsection Title`) for secondary subsections.
*   **Avoid H4+**: Limit heading depth to H3 for better readability and Docusaurus sidebar generation.

### Paragraphs
*   Keep paragraphs concise and focused on a single idea.
*   Use a blank line to separate paragraphs.

### Emphasis
*   **Bold**: Use double asterisks for bold text (`**bold text**`).
*   *Italics*: Use single asterisks for italic text (`*italic text*`).

### Lists
*   **Unordered Lists**: Use hyphens (`- `) or asterisks (`* `) for bullet points.
*   **Ordered Lists**: Use numbers followed by a period (`1. `).
*   Indent sub-lists with two spaces.

### Code Blocks
*   **Fenced Code Blocks**: Use triple backticks (```) to define code blocks.
*   **Language Tag**: Always specify the language for syntax highlighting (e.g., ````python`, ````javascript`, ````bash`).
*   **Runnable Examples**: Prefer minimal, runnable code examples where possible.
*   **Inline Code**: Use single backticks (`` `inline code` ``) for inline code snippets.

### Diagrams and Images
*   **Diagrams**: Embed ASCII art, Mermaid diagrams, or provide conceptual descriptions.
    *   For Mermaid diagrams, use the ````mermaid` fenced code block.
    *   For conceptual descriptions, ensure they are clear and self-explanatory.
*   **Image Paths**: Use relative paths for images, typically stored in a `static/img/` subdirectory within the Docusaurus project or specific chapter directories.

### Links
*   **Internal Links**: Use relative paths to link to other chapters or sections within the book (`[link text](/docs/chapter-slug)`).
*   **External Links**: Use full URLs for external resources (`[link text](https://example.com)`).

### Tables
*   Use standard Markdown table syntax for tabular data.
*   Ensure columns are aligned for readability.

## II. Code Style Guidelines

*   **Consistency**: Maintain consistent code style across all examples.
*   **Readability**: Prioritize clear, well-commented, and easy-to-understand code.
*   **Minimalism**: Code examples should be minimal and focus on illustrating the concept.
*   **Language-Specific**: Adhere to conventional style guides for Python (PEP 8), JavaScript, etc., as appropriate for the language used.

## III. Content Structure and Requirements

*   **Learning Objectives**: Each chapter must start with clearly defined learning objectives.
*   **Sections**: Chapters should have 3-6 primary sections (H2) and relevant subsections (H3).
*   **Examples**: Provide practical examples to illustrate concepts.
*   **Exercises**: Include "What to practice" exercises at the end of each chapter.
*   **Word Count**: Chapters should be between 800-1500 words.
*   **Terminology**: Provide brief definitions on first use; add a glossary entry if the term recurs frequently.

## IV. Metadata JSON Wrapper

Each chapter's Markdown file (e.g., `index.md`) must begin with a YAML front matter block containing the following structure for Docusaurus and project traceability:

````yaml
---
filename: "NN-chapter-slug.md"
title: "Chapter Title"
sidebar_label: "Chapter Title"
spec_reference: ["spec:section-id"]
content: "<cleaned Markdown>"
---
````
**Note**: The `content` field should ideally be the raw Markdown of the chapter, though Docusaurus will process the main file content. The `spec_reference` should point to the specific section(s) in the main book specification (`specs/physical-ai-humanoid-robotics/spec.md`) that the chapter addresses.
