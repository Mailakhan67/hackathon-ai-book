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

*   **Diagram Types**: Chapters should incorporate diagrams to illustrate complex concepts, architectures, or workflows. Preferred types include:
    *   **Mermaid Diagrams**: For flowcharts, sequence diagrams, class diagrams, or state diagrams that can be rendered directly from Markdown code. Use the ````mermaid` fenced code block.
    *   **ASCII Art**: For simple, text-based diagrams, especially useful for illustrating CLI interactions or network topologies directly within the text.
    *   **Conceptual Images**: For more complex visual representations that cannot be effectively conveyed via Mermaid or ASCII art. These should be high-resolution, clear, and accompanied by descriptive captions.
*   **Generation Guidelines**:
    *   Ensure all diagrams directly support the accompanying text and clarify concepts.
    *   For Mermaid diagrams, validate syntax using an online editor (e.g., Mermaid Live Editor) to prevent rendering issues.
    *   For conceptual images, provide source or ensure they are royalty-free. Store them in a dedicated `img/` subdirectory within the chapter's folder (e.g., `my-website/docs/ros2/img/`).
    *   All diagrams and images must be accessible, with descriptive alt text for conceptual images.

### Links
*   **Internal Links**: Use relative paths to link to other chapters or sections within the book (`[link text](/docs/chapter-slug)`).
*   **External Links**: Use full URLs for external resources (`[link text](https://example.com)`).

### Tables
*   Use standard Markdown table syntax for tabular data.
*   Ensure columns are aligned for readability.

## II. Code Style Guidelines

### Code Examples: Runnable vs. Conceptual

*   **Runnable Examples**: Prefer minimal, self-contained, and directly runnable code examples whenever possible. These examples should be tested to ensure they function as described.
    *   Place runnable examples in designated `code/` directories, with clear instructions on how to set up and run them.
    *   Refer to these runnable examples within the chapter text and link to their source files in the `code/` directory.
*   **Conceptual Examples**: For complex algorithms or system architectures where a full runnable example is impractical or would distract from the core concept, use conceptual code snippets.
    *   Conceptual snippets should focus on illustrating key logic or data structures without requiring a full execution environment.
    *   Clearly state if an example is conceptual and not intended for direct execution.

### Code Snippet Formatting

*   **Fenced Code Blocks**: Use triple backticks (```) to define multi-line code blocks.
*   **Language Tag**: Always specify the language for syntax highlighting immediately after the opening backticks (e.g., ````python`, ````javascript`, ````bash`).
*   **Inline Code**: Use single backticks (`` `inline code` ``) for inline code snippets, variable names, function names, and file paths within the text.
*   **Consistency**: Maintain consistent code style across all examples. Adhere to conventional style guides for the specific language used (e.g., PEP 8 for Python, ESLint/Prettier configurations for JavaScript/TypeScript).
*   **Readability**: Prioritize clear, well-commented, and easy-to-understand code.
*   **Minimalism**: Code examples should be minimal and focus on illustrating the concept, avoiding unnecessary boilerplate.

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

## V. Citation Style Guidelines

All external sources, including research papers, books, articles, and significant online resources, must be cited using APA (American Psychological Association) 7th edition style. This applies to both in-text citations and a "References" section at the end of each chapter where applicable, or as a consolidated list for the entire book.

### In-Text Citations for References

*   **General**: (Author, Year)
    *   Example: (Smith, 2023)
*   **Multiple Authors**: (Author1 & Author2, Year) for two authors; (Author1 et al., Year) for three or more.
    *   Example: (Johnson & Lee, 2022), (Brown et al., 2021)
*   **Direct Quotations**: Include page number or paragraph number.
    *   Example: (Doe, 2020, p. 45) or (Doe, 2020, para. 3)

### Citing Code, Algorithms, or Software

When referencing specific code, algorithms, or software:

*   **In-text**: Cite the author(s) and year of the original publication or release.
    *   Example: The proposed algorithm (Chen & Wang, 2019) utilizes...
*   **Code Comments**: For direct inclusion or significant adaptation of external code snippets, include a comment at the top of the relevant code block.
    *   Format: `// Source: Author, Year, Title, URL` or `# Source: Author, Year, Title, URL`
    *   Example (Python):
        ```python
        # Source: OpenAI, 2023, GPT-4 API documentation, https://openai.com/docs/gpt-4
        def generate_response(prompt):
            # ...
        ```
    *   Example (TypeScript):
        ```typescript
        // Source: Docusaurus Documentation, 2023, Theming, https://docusaurus.io/docs/styling-layout#theming
        import { createTheme } from '@mui/material/styles';
        // ...
        ```

### References List

If a chapter contains numerous citations, include a "References" section at the end of the chapter. Otherwise, references will be consolidated at the book level.

*   **Book**: Author, A. A. (Year). *Title of work*. Publisher.
*   **Journal Article**: Author, A. A. (Year). Title of article. *Title of Periodical, volume*(issue), pages. DOI
*   **Webpage**: Author, A. A. (Year, Month Day). *Title of webpage*. Site name. URL
*   **Software/Code**: Author, A. A. (Year). *Title of software/code* (Version number) [Software/Code]. Publisher/Repository. URL
