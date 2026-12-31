# Development instructions

Read `README.md` and `CONTRIBUTING.md` before editing. Follow the maintainer's current engineering standards when available. Use the repository instructions for project-specific checks.

Work on a topic branch, preserve unrelated changes and report which checks ran. Get explicit authorization before merging, deploying, publishing or sending live Discord messages.

Read `PROJECT-STANDARDS.md` for compatibility requirements.

## Default constraints

- Implement the user's requirements, not imagined product features.
- Keep changes focused; preserve existing architecture and any user edits.
- No filler text, dummy interactions, unrequested UI, gratuitous decoration or dependencies.
- For a NEW UI with no palette specified, use white/black/gray neutrals, blue for primary actions, red for errors/danger, and green for success/status. Use additional semantic colors only when justified. Established brand/reference or explicit user direction takes precedence. Never mandate font sizes, a specific layout, or a UI library. Enforce readability, accessible interactions, clear hierarchy, natural copy, and real screen verification.
- Simple UI copy does not mean unfinished visual design: avoid generic AI-slop UI and leverage appropriate vetted OSS/components when quality improves.
- Preserve feature parity and behavior across existing Web/Desktop variants unless the task explicitly changes them.
- Design every screen for a first-time user with no knowledge of development history. When removing a feature, remove its UI and explanations; **never add a notice saying the removed feature no longer works**.
- Never copy user requests, developer instructions, changelog remarks or AI commentary into product UI. Keep user-facing language short, natural and necessary; make navigation self-evident through layout, controls, and labels, not verbose coaching.
- For UI changes verify rendered screens and real interactions in the applicable app/browser. Compare reference material carefully when reproduction is required.
- Run relevant checks; do not report any unexecuted check as passing.
- Do not push, publish, deploy, release or perform destructive operations unless asked.
- Report changes, verification and remaining limitations concisely.

## Precedence

User's explicit instructions → project-specific rules and actual product requirements → shared standards → generic conventions, subject to safety/legal requirements.

Where the standard lacks a product-specific value (brand, tokens, framework, tests, commands), refer to `PROJECT-STANDARDS.md`. Do not invent a universal requirement.
