Project: AI/Spec-Driven Book Creation using Docusaurus, Claude Code, and Spec-Kit-Plus.

Target audience: Students, developers, and researchers interested in Physical AI, humanoid robotics, ROS 2, Gazebo, Unity, NVIDIA Isaac, and Vision-Language-Action (VLA) systems.

Focus: Teach the bridge from digital AI to embodied intelligence. Students learn to design, simulate, and deploy humanoid robots with integrated AI systems, LLM conversational control, and perception-action pipelines.

Core Modules:
1. ROS 2: Middleware, nodes, topics, services, URDF, Python integration.
2. Digital Twin (Gazebo & Unity): Simulation, physics, rendering, sensors.
3. NVIDIA Isaac: AI perception, manipulation, reinforcement learning, sim-to-real transfer.
4. Vision-Language-Action (VLA): Voice commands, cognitive planning, multi-modal interaction.
5. Capstone: Autonomous humanoid performing a sequence of tasks in simulation/real edge deployment.

Chapter Requirements:
- Each chapter: 800–1500 words.
- Include H1/H2/H3 hierarchy, learning objectives, examples, exercises, and “what to practice” prompts.
- At least one diagram (ASCII/Mermaid/conceptual description) per chapter.
- Metadata JSON wrapper per chapter:
  {
    "filename": "NN-chapter-slug.md",
    "title": "Chapter Title",
    "sidebar_label": "Chapter Title",
    "spec_reference": ["spec:section-id"],
    "content": "<cleaned Markdown>"
  }
- All chapters traceable to spec lines, prompts, and memory history.

Success Criteria:
- Covers all modules and learning outcomes.
- Readers can understand Physical AI principles, humanoid control, and simulation pipelines.
- Examples are runnable or conceptually accurate.
- Book builds successfully with Docusaurus and deploys to GitHub Pages.
- Spec-driven workflow maintained: specs/, memory/, protocols/ directories complete.

Constraints:
- Markdown output compatible with Docusaurus.
- Iterative content generation via Claude Code: draft → revise → finalize.
- Exclude: full hardware procurement guide, commercial product comparisons, ethical discussions outside implementation context.
- Spec-driven modularity: Chapters independent, spec references clear, prompt history saved.
