
# CLAUDE.md

# Spendly - Project Instructions

## 1. Project Overview

Spendly is a web-based expense tracker designed to help users manage their personal finances.

The primary goal is to provide a simple, intuitive, and visually appealing platform where users can:
- Track their daily expenses.
- Categorize their spending.
- View spending patterns.
- Monitor monthly expenses.
- Filter transactions by date.
- Understand where their money goes.

The application should have a clean, modern, responsive interface with a consistent design throughout.

Always prioritize simplicity, usability, maintainability, and a good user experience.

---

## 2. Technology Stack

The current project uses:

### Backend
- Python
- Flask 3.1.3
- Werkzeug 3.1.6

### Frontend
- HTML5
- CSS3
- JavaScript
- Jinja2 Templates

### Testing
- pytest
- pytest-flask

### Other
- Git and GitHub
- Flask's built-in development server

Do not introduce additional frameworks or dependencies unless they are genuinely necessary.

Before installing a new dependency, check whether the existing stack can accomplish the task.

---

## 3. Project Structure

The current repository follows this structure:

```text
Spendly/
│
├── database/
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
├── templates/
│   ├── base.html
│   ├── landing.html
│   ├── login.html
│   ├── register.html
│   ├── terms.html
│   └── privacy.html
│
├── app.py
├── requirements.txt
├── .gitignore
└── CLAUDE.md
```

This represents the intended/current application structure. Always inspect the actual repository before assuming a file exists.

Do not unnecessarily reorganize the project or rename existing files.

---

## 4. Application Architecture

### Flask Backend

`app.py` is the main Flask application entry point.

It currently contains the following routes:

| Route | Purpose |
|---|---|
| `/` | Landing page |
| `/register` | Registration page |
| `/login` | Login page |
| `/terms` | Terms and Conditions |
| `/privacy` | Privacy Policy |
| `/logout` | Logout placeholder |
| `/profile` | Profile placeholder |
| `/expenses/add` | Add expense placeholder |
| `/expenses/<int:id>/edit` | Edit expense placeholder |
| `/expenses/<int:id>/delete` | Delete expense placeholder |

Use Flask's `url_for()` function when generating internal URLs in templates.

Example:

```html
<a href="{{ url_for('login') }}">Login</a>
```

Do not unnecessarily hardcode internal application URLs.

### Jinja2 Templates

All HTML templates belong inside `templates/`.

Use template inheritance wherever possible.

`base.html` is the common layout and contains:
- HTML document structure.
- Navigation bar.
- Main content block.
- Footer.
- Global stylesheet.
- Global JavaScript.

Child templates should extend the base layout:

```html
{% extends "base.html" %}

{% block title %}Page Title — Spendly{% endblock %}

{% block content %}
    <!-- Page content -->
{% endblock %}
```

Use the existing `content`, `head`, and `scripts` blocks appropriately.

Avoid duplicating the navbar, footer, and common document structure.

---

## 5. Design System and UI Guidelines

Spendly should maintain a consistent visual identity.

### Design Direction

- Modern fintech/SaaS aesthetic.
- Minimal and clean layouts.
- Professional typography.
- Balanced whitespace.
- Subtle borders and shadows.
- Consistent spacing and alignment.
- Smooth but restrained interactions.

### Typography

The existing base template imports:
- DM Sans
- DM Serif Display

Prefer these fonts for consistency.

### Colors

Use the existing CSS variables and styles defined in:

`static/css/style.css`

Do not introduce a completely different color palette for individual pages.

Use consistent colors for:
- Primary actions.
- Secondary actions.
- Backgrounds.
- Borders.
- Text.
- Success and error messages.

### Responsive Design

Every new page must work properly on:
- Desktop.
- Laptop.
- Tablet.
- Mobile.

Avoid horizontal scrolling and overflowing elements.

### Reusable Components

Reuse existing CSS classes and components whenever possible.

If a reusable component is required, implement it in a way that can be shared across multiple pages.

Do not duplicate large blocks of CSS or JavaScript unnecessarily.

---

## 6. Frontend Development Guidelines

### HTML

- Use semantic HTML5 elements.
- Maintain proper heading hierarchy.
- Add labels to form inputs.
- Use appropriate input types.
- Ensure accessible navigation and controls.
- Avoid unnecessary inline styling.

### CSS

All global styles should remain in:

`static/css/style.css`

Use page-specific styles in a separate stylesheet only when justified.

Avoid:
- Excessive `!important`.
- Duplicate CSS declarations.
- Unnecessary absolute positioning.
- Hardcoded dimensions that break responsiveness.
- Randomly changing existing design variables.

### JavaScript

Global JavaScript belongs in:

`static/js/main.js`

Use page-specific JavaScript in the template's `scripts` block when appropriate.

Follow these principles:
- Write readable and maintainable code.
- Avoid unnecessary global variables.
- Check that DOM elements exist before attaching event listeners.
- Handle invalid user input.
- Avoid unnecessary libraries.
- Ensure interactive elements work on mobile.

---

## 7. Backend Development Guidelines

- Keep Flask route handlers readable.
- Separate responsibilities wherever appropriate.
- Use appropriate HTTP methods.
- Validate all user inputs on the server.
- Never trust frontend validation alone.
- Handle errors gracefully.
- Avoid unnecessary global state.
- Use Flask's `render_template()` for rendering HTML pages.
- Use `redirect()` and `url_for()` for navigation when appropriate.

Do not implement fake backend functionality merely to make a UI appear functional.

If a feature requires database integration, inspect the existing database implementation first.

Do not assume a particular database, schema, or ORM without verifying the existing files.

---

## 8. Authentication and Security

Authentication-related functionality must follow secure practices.

Important requirements:

- Never store passwords in plaintext.
- Use Werkzeug password hashing utilities.
- Validate registration and login inputs.
- Prevent unauthorized access to protected pages.
- Use Flask sessions appropriately.
- Protect state-changing forms against CSRF attacks.
- Never expose passwords, secret keys, or sensitive configuration.
- Keep secrets outside source control.
- Use environment variables for sensitive configuration.

Never hardcode production credentials or API keys.

---

## 9. Expense Management Guidelines

The main purpose of Spendly is expense tracking.

Future expense-related functionality should follow these principles:

### Expense Information

An expense may contain:
- Amount.
- Category.
- Date.
- Description.

Inspect the existing database design before modifying or extending the data model.

### Expense Operations

The application is expected to support:
- Adding expenses.
- Viewing expenses.
- Editing expenses.
- Deleting expenses.
- Filtering expenses by date.
- Grouping expenses by category.
- Viewing spending summaries.

### Validation

- Expense amounts must be valid positive numbers.
- Dates must be valid.
- Required fields must not be empty.
- Users must only be able to access their own expense records.
- Invalid operations should produce clear error messages.

Do not implement features that are not requested.

---

## 10. Privacy and Legal Pages

Spendly contains dedicated pages for:

- Terms and Conditions (`/terms`)
- Privacy Policy (`/privacy`)

Both pages should:
- Extend `base.html`.
- Maintain the existing Spendly design.
- Be responsive.
- Use readable section headings.
- Provide easy navigation.
- Avoid duplicating the common layout.

Do not invent legal commitments, security guarantees, third-party integrations, data collection practices, or contact information.

Legal content must accurately reflect the actual application's implementation.

Use clearly marked placeholders when essential information is unavailable.

---

## 11. Coding Standards

Follow these rules for all code changes:

1. Prefer simple and readable solutions.
2. Avoid unnecessary abstractions.
3. Keep functions focused on a single responsibility.
4. Use meaningful variable and function names.
5. Avoid duplicating existing functionality.
6. Follow the existing coding style.
7. Do not introduce unnecessary dependencies.
8. Do not modify unrelated files.
9. Preserve existing functionality when implementing new features.
10. Do not silently remove existing code or functionality.

Before changing a file, understand how it interacts with the rest of the application.

---

## 12. Git Guidelines

- Work with the existing Git repository.
- Do not overwrite existing commits.
- Do not force-push.
- Do not modify Git history unless explicitly requested.
- Do not commit `.env`, credentials, virtual environments, or generated files.
- Keep changes focused and logically organized.

Never execute destructive Git commands without explicit permission.

---

## 13. Testing and Verification

After implementing a feature:

1. Check for Python syntax errors.
2. Verify Flask routes.
3. Check template inheritance.
4. Verify static file paths.
5. Test form validation.
6. Test responsive layouts.
7. Check browser console errors.
8. Run relevant existing tests.

Use:

```bash
python -m pytest
```

Run the Flask development server using:

```bash
python app.py
```

The current application runs on port `5001`.

Verify the affected functionality before considering a task complete.

---

## 14. How Claude Should Work

Before implementing any task:

1. Inspect the relevant files.
2. Understand the existing architecture.
3. Identify dependencies and affected components.
4. Reuse existing functionality wherever possible.
5. Make the smallest reasonable set of changes.

While implementing:

- Follow the existing project structure.
- Preserve the established UI design.
- Avoid unnecessary refactoring.
- Keep frontend and backend behavior consistent.
- Do not assume a feature exists just because it is mentioned in this file.

After implementing:

1. Summarize the changes.
2. List the files modified.
3. Explain any new dependencies.
4. Mention any assumptions.
5. Report tests performed and their results.
6. Clearly identify anything that still needs manual configuration.

If requirements are ambiguous, ask for clarification instead of making major architectural decisions.

---

## 15. Most Important Rule

**Treat the existing Spendly codebase as the source of truth.**

This file provides development guidelines, not permission to invent functionality or restructure the application.

Always inspect the actual implementation before making changes.

Prioritize:
- Correctness.
- Security.
- Maintainability.
- Consistency.
- User experience.
