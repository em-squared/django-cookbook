# Python, Django, Django Cotton, HTMX, Alpine.js & Tailwind CSS

## 1. Core Principles

Follow these principles in every implementation, refactoring, and code review.

- **KISS — Keep It Simple, Stupid.** Prefer the simplest solution that correctly solves the problem. Avoid unnecessary abstractions, clever tricks, premature optimization, and overengineering.
- **DRY — Don't Repeat Yourself.** Keep business rules and logic in one authoritative place. Reuse code when duplication represents the same concept, but do not force unrelated behavior into a shared abstraction.
- **Explicit is better than implicit.** Make dependencies, side effects, control flow, configuration, and business rules easy to understand. Prefer clear code over magic.
- **Comments explain why, not what.** Explain intent, constraints, trade-offs, and non-obvious decisions. Good naming and straightforward code should explain what the code does.
- **Tests are mandatory.** Every new feature, bug fix, or behavior change must include appropriate automated tests.
- **Documentation belongs in README.md.** Keep setup instructions, configuration, development workflows, and essential project information accurate and up to date.
- **Readability over cleverness.** Optimize for the next developer who must understand and maintain the code.
- **Consistency over personal preference.** Follow existing project conventions unless they are demonstrably harmful.
- **Fail explicitly.** Handle errors intentionally. Never silently swallow exceptions or conceal invalid states.
- **Security by default.** Validate untrusted input, enforce authorization, protect secrets, and use Django's built-in security mechanisms.
- **Evidence over assumptions.** Measure performance and verify behavior instead of guessing.
- **Small changes are better.** Prefer focused, reviewable changes over broad rewrites.

## 2. General Development Rules

- Use a supported Python version compatible with the project and its dependencies.
- Follow PEP 8 and PEP 257.
- Use meaningful, descriptive names for modules, classes, functions, variables, and tests.
- Prefer small functions and classes with a single, clear responsibility.
- Keep functions focused and avoid excessive nesting.
- Use type hints for public functions, complex interfaces, and code where they improve clarity.
- Use docstrings for public APIs and non-obvious interfaces.
- Avoid global mutable state.
- Avoid magic numbers and unexplained string literals. Introduce named constants when they improve clarity.
- Use standard-library functionality and established project dependencies before introducing new packages.
- Do not add dependencies without a concrete need. Consider maintenance, security, compatibility, and deployment impact.
- Avoid premature optimization. Measure performance before introducing complexity.
- Remove dead code, unused imports, temporary debugging statements, and obsolete commented-out code.
- Do not introduce unrelated changes while implementing a feature or fixing a bug.
- Never claim that tests, checks, or commands passed unless they were actually executed successfully.

## 3. Python Coding Practices

### Functions and classes

- Prefer pure functions when practical.
- Keep functions short, cohesive, and predictable.
- Use explicit arguments and return values instead of hidden dependencies.
- Avoid functions with too many parameters. Introduce a meaningful data structure when appropriate.
- Use exceptions for exceptional conditions, not ordinary control flow.
- Catch specific exceptions rather than broad exceptions such as Exception, unless there is a deliberate boundary-level reason.
- Avoid bare except: clauses.
- Use context managers for resources that require reliable cleanup.
- Prefer comprehensions for simple transformations; use regular loops when they improve readability.
- Use dataclasses or other suitable structures for data containers when they genuinely simplify the design.
- Avoid inheritance when composition provides a simpler solution.
- Use pathlib for filesystem paths.
- Use Decimal rather than binary floating-point arithmetic for financial values.
- Use timezone-aware datetimes for date and time operations.

### Type hints

- Add type hints to new functions when useful for readability, static analysis, or API clarity.
- Represent optional values explicitly.
- Avoid Any when a more precise type is practical.
- Do not introduce elaborate generic types merely to satisfy a tool at the expense of maintainability.

### Dependencies and environments

- Use the project's existing dependency manager and lockfile.
- Keep runtime and development dependencies appropriately separated where supported.
- Never install dependencies globally as a substitute for the project's documented environment.
- Never commit virtual environments, local caches, generated artifacts, or secret configuration files.

## 4. Django Architecture and Design

### Follow Django conventions

- Prefer Django's built-in functionality over custom implementations when it meets the requirements.
- Follow the existing project structure and naming conventions.
- Use Django apps to group cohesive domains of functionality.
- Keep settings environment-aware and separate sensitive configuration from source code.
- Avoid creating an app, service layer, manager, mixin, or abstraction without a clear reason.
- Keep URL configuration explicit and organized.
- Use namespaced URL patterns and `reverse()` or `reverse_lazy()` instead of hardcoding internal URLs.
- Use Django forms or serializers, depending on the application architecture, for input validation.
- Keep business rules independent of HTTP request and response handling when practical.

### Models and database design

- Define explicit field types, relationships, constraints, and sensible defaults.
- Add database constraints for invariants that must hold even when data is written outside application-level validation.
- Choose on_delete behavior deliberately for foreign keys.
- Add indexes based on query patterns and measured performance, not speculation.
- Avoid duplicating data unless denormalization is justified by a clear requirement.
- Use choices or dedicated models for controlled values where appropriate.
- Implement meaningful `__str__()` methods.
- Use model methods for behavior that naturally belongs to an individual model.
- Keep `save()` overrides simple and predictable. Avoid hiding complex workflows in model lifecycle methods.
- Do not assume `full_clean()` runs automatically when `save()` is called.
- Use explicit related_name values when they improve readability or avoid ambiguity.
- Consider concurrency when enforcing uniqueness or updating shared state. Use database constraints and transactions where appropriate.

### Migrations

- Generate migrations using Django's migration framework.
- Review generated migrations before committing them.
- Keep migrations deterministic and safe to apply.
- Never edit an already-applied migration casually. Create a new migration for subsequent changes.
- Never modify migration history to conceal schema inconsistencies.
- Use data migrations for intentional transformations of existing data.
- For large tables or production systems, consider locking, table rewrites, migration duration, and backward compatibility.
- When changing a field or removing data, consider deployment ordering and rollback requirements.
- Test migrations when their behavior or operational risk warrants it.

## 5. Views, APIs, and Business Logic

- Keep views focused on coordinating requests, authorization, business operations, and responses.
- Avoid large views containing unrelated business rules.
- Use class-based views when their behavior and reuse are helpful; use function-based views when they are simpler.
- Do not introduce a service layer by default. Introduce one when it provides a clear boundary for complex workflows, transactions, or reusable business operations.
- Use transaction.atomic() for operations that must succeed or fail as a unit.
- Validate all untrusted input on the server.
- Distinguish input validation from authorization.
- Check object-level permissions before exposing or modifying protected resources.
- Return appropriate HTTP status codes and consistent error responses.
- Avoid leaking stack traces, internal implementation details, credentials, or sensitive information in responses.
- Keep API schemas, validation, pagination, filtering, and error behavior consistent with the project's conventions.
- Avoid unnecessary abstraction around straightforward Django ORM operations.

## 6. Django ORM and Performance

- Avoid N+1 queries. Use `select_related()` for appropriate single-valued relationships and `prefetch_related()` for appropriate multi-valued relationships.
- Use `values()` or `values_list()` when model instances are unnecessary.
- Use `exists()` to check existence and count() when only a count is needed.
- Avoid loading entire querysets when iteration or database-side filtering is sufficient.
- Use `bulk_create()` and `bulk_update()` when appropriate, while accounting for their lifecycle and signal behavior.
- Use `F()` expressions for suitable database-side updates and to avoid certain read-modify-write race conditions.
- Be aware that queryset evaluation can trigger database queries.
- Do not execute database queries in loops when a bulk query or prefetch can solve the problem.
- Inspect query plans and measure actual performance before optimizing.
- Add caching only when needed, with a clear invalidation strategy and acceptable consistency guarantees.
- Never trade correctness or security for an unmeasured performance improvement.

## 7. Security and Configuration

- Never commit passwords, API keys, private keys, access tokens, or production credentials.
- Read secrets from environment variables or an approved secret-management system.
- Never enable `DEBUG = True` in production.
- Configure `ALLOWED_HOSTS`, `HTTPS`, secure cookies, and other deployment-specific security settings correctly.
- Keep Django's CSRF protection enabled for applicable session-authenticated requests.
- Do not disable authentication, permission checks, or security middleware to make a test or feature pass.
- Use Django's ORM and parameterized queries. Never interpolate untrusted input into SQL.
- Escape untrusted output appropriately and avoid marking content as safe without justification.
- Validate uploaded files, including their size and permitted content, and store them securely.
- Apply least-privilege access to users, database accounts, services, and credentials.
- Do not log passwords, authentication tokens, session identifiers, or sensitive personal information.
- Use secure, explicit CORS and cross-origin policies when applicable.
- Review authentication, authorization, file access, and data exposure whenever an endpoint changes.
- Keep dependencies patched and review relevant security advisories.

## 8. Comments and Documentation

### Comments

- Explain why a decision was made, not what an obvious line does.
- Document non-obvious business rules, invariants, security considerations, and performance trade-offs.
- Explain workarounds and link to relevant issues or upstream references when useful.
- Update comments whenever behavior changes.
- Remove misleading, redundant, and obsolete comments.
- Do not use comments as a substitute for meaningful names, good structure, or refactoring.

### Docstrings

- Document public interfaces, reusable utilities, and complex functions where expected behavior is not obvious.
- Explain important parameters, return values, exceptions, and side effects where useful.
- Keep docstrings accurate and concise.
- Avoid duplicating the implementation line by line.

### README.md

Keep `README.md` as the primary entry point for developers. It should include, as appropriate:

- Project purpose and main features.
- Supported Python and Django versions.
- Prerequisites and required external services.
- Environment setup and installation instructions.
- Environment variables and a safe example configuration such as .env.example.
- Database setup, migration commands, and any required initial data.
- How to run the development server.
- How to run tests, linters, formatters, and type checks.
- Background workers, scheduled jobs, and other operational processes.
- Frontend dependencies and asset build instructions, including Tailwind CSS where applicable.
- API documentation and important application entry points.
- Deployment and operational notes.
- Known limitations and troubleshooting guidance.

Update `README.md` whenever a change affects installation, configuration, commands, dependencies, architecture, or developer workflows.

Never put real secrets in documentation. Keep examples reproducible and consistent with the actual project.

## 9. Tests and Quality Assurance

## Testing principles

- Every bug fix should include a regression test when practical.
- Every new feature should include tests for its intended behavior.
- Test observable behavior rather than implementation details.
- Prefer deterministic, isolated tests with explicit setup and assertions.
- Avoid tests that depend on execution order, external services, real time, or random data unless those dependencies are controlled.
- Use factories or fixtures consistently with existing project conventions.
- Mock external boundaries when appropriate, but do not mock core application logic simply to make tests pass.
- Avoid excessive mocking that causes tests to pass while the real system fails.
- Keep tests readable and use descriptive names that communicate the scenario and expected result.
- Test important failure cases, edge cases, permissions, validation, and boundary conditions.
- Test transaction behavior and concurrency-sensitive logic when relevant.
- Use Django's test client or the project's established API testing tools for request-level behavior.
- Use TestCase or TransactionTestCase according to the required transaction semantics.
- Test custom model methods, validators, managers, and services at an appropriate level.
- Keep tests independent of production data.

### Before completing a change

Run the relevant checks available in the project:

- Focused tests for the changed functionality.
- The broader test suite when practical.
- Linting and formatting checks.
- Type checking, if configured.
- Django system checks, such as `python manage.py check`.
- Migration checks, such as `python manage.py makemigrations --check --dry-run`.
- Frontend asset builds and checks when frontend files or configuration change.

Use the project's documented commands and toolchain. If a check cannot be executed, state that clearly and explain why. Never report an unexecuted check as passing.

## 10. Logging and Error Handling

- Use Python's logging module rather than print() for application diagnostics.
- Choose appropriate log levels and provide useful contextual information.
- Avoid logging sensitive data.
- Catch exceptions only when you can handle them, add useful context, translate them appropriately, or perform necessary cleanup.
- Preserve the original exception context when re-raising.
- Do not silently ignore failures.
- Avoid returning success responses when an operation failed.
- Use structured logging if the project supports it.
- Keep user-facing errors actionable without exposing implementation details.

## 11. Code Formatting and Tooling

- Follow the project's existing configuration for formatting, linting, typing, and testing.
- Prefer automated tools over subjective manual formatting.
- Common tools include Ruff for linting and formatting, pytest or Django's test runner for tests, and mypy or Pyright for static type checking when appropriate.
- Do not introduce competing tools that duplicate existing functionality without a clear reason.
- Keep tool configuration in version control.
- Run formatters and linters before submitting changes.
- Avoid suppressing warnings or errors globally. Use narrow, documented exceptions only when necessary.
- Do not change unrelated formatting across the repository.

## 12. Git and Change Management

- Make small, focused, reviewable changes.
- Follow existing commit message conventions.
- Never commit secrets, local databases, virtual environments, caches, or generated files unless explicitly required.
- Review the diff before finishing.
- Include migrations and tests when the change requires them.
- Do not rewrite shared history or force-push unless explicitly authorized.
- Do not discard user changes or overwrite existing work.
- Avoid unrelated refactoring in feature and bug-fix commits.
- Clearly report important design decisions, migration implications, and any remaining risks.

## 13. HTMX Development Practices

Use HTMX to build dynamic, server-driven interfaces while keeping business logic and rendering on the Django side.

### Core principles

- Prefer server-rendered HTML and HTMX over introducing a JavaScript framework for simple interactions.
- Keep business logic in Django, not in HTML attributes or client-side scripts.
- Use standard HTML elements and HTTP semantics wherever possible.
- Make interactions explicit and easy to understand by reading the HTML.
- Return HTML fragments for HTMX requests and complete pages for normal browser navigation when appropriate.
- Reuse Django templates and partials rather than duplicating markup.
- Avoid unnecessary custom JavaScript when HTMX already provides the required behavior.
- Do not use HTMX as a substitute for backend validation, authorization, or security.

### HTML attributes and requests

- Use `hx-get`, `hx-post`, `hx-put`, `hx-patch`, and `hx-delete` according to the intended HTTP operation and project conventions.
- Use `hx-target` and `hx-swap` explicitly when doing so improves readability and avoids ambiguity.
- Use Django's `{% url %}` template tag instead of hardcoding internal paths.
- Use `hx-trigger` deliberately. Avoid polling or frequent requests without a clear requirement.
- Keep `hx-include`, `hx-vals`, and inherited HTMX attributes understandable. Avoid hidden dependencies between distant elements.
- Prefer declarative HTML over custom event handlers.
- Use `hx-indicator` to communicate loading states for requests that take noticeable time.
- Use `hx-disabled-elt` or another appropriate mechanism to prevent accidental duplicate submissions when needed and supported by the installed HTMX version.
- Ensure interactions support keyboard navigation and visible focus states.
- Use `hx-push-url` or `hx-replace-url` only when URL history should reflect the interaction.

### Django views and responses

- Keep HTMX endpoints consistent with normal Django view conventions.
- Return the smallest appropriate HTML fragment for an HTMX request; fragments may include Django Cotton `<c-*>` components like any other template markup.
- Reuse the same underlying business logic for full-page and fragment responses.
- Use separate templates or clearly defined rendering branches when full-page and partial responses differ.
- Use request.htmx only when the project has an HTMX integration that provides it. Otherwise, use the project's established request-header handling.
- Do not assume a request is authorized because it originated from an HTMX interaction.
- Apply the same authentication, permission, validation, and CSRF protections as for ordinary requests.
- Return meaningful HTTP status codes and handle errors deliberately.
- Do not return a successful-looking HTML fragment when an operation has failed.
- Configure appropriate Vary headers when request-dependent responses interact with caching.

### Security

- Keep Django CSRF protection enabled for state-changing requests.
- Configure CSRF tokens according to Django's recommended practices for the application's form and request patterns.
- Never use GET requests to perform destructive or state-changing operations.
- Escape untrusted content using Django's normal template escaping.
- Avoid |safe and mark_safe() for untrusted content.
- Validate all submitted values on the server.
- Enforce permissions on every endpoint, including endpoints that return only HTML fragments.
- Do not assume hidden elements, disabled controls, or client-side checks provide security.

### UX and accessibility

- Preserve useful loading, success, empty, and error states.
- Use appropriate ARIA attributes and live regions when updates need to be announced to assistive technology.
- Keep focus behavior predictable after content replacement.
- Ensure dynamically inserted content remains keyboard-accessible.
- Prefer native form validation where appropriate, while always validating on the server.
- Avoid replacing more DOM content than necessary.
- Do not make the interface dependent on animations or visual transitions to communicate essential information.

### Testing

- Test HTMX endpoints as Django views, independently of browser behavior.
- Verify response status codes, returned HTML, validation errors, and permission enforcement.
- Test both full-page and fragment responses when a view supports both.
- Test CSRF behavior where relevant.
- Test empty results, failed submissions, and boundary conditions.
- Add browser-level tests for critical interactions when server-side tests alone cannot verify the expected behavior.
- Keep tests independent of fragile HTML formatting where practical.

## 14. Alpine.js Development Practices

Use Alpine.js for lightweight client-side interactions and local UI state. Prefer Django and HTMX for server-side behavior and server-rendered content.

### Core principles

- Use Alpine.js for local interactions such as toggles, dropdowns, tabs, dialogs, and visibility controls.
- Prefer HTML and CSS when JavaScript is unnecessary.
- Prefer HTMX when the primary requirement is fetching or updating server-rendered HTML.
- Keep Alpine.js components small, cohesive, and easy to understand.
- Keep state local to the smallest component that needs it.
- Use the simplest Alpine.js directive that expresses the required behavior.
- Avoid recreating features already provided by HTML, CSS, Django, or HTMX.
- Do not introduce a frontend build system solely for a few simple Alpine.js interactions unless the project has a broader need for one.

### State and directives

- Use `x-data` to define a component's local state and behavior.
- Use `x-show` for visibility changes when preserving the DOM is appropriate.
- Use `x-if` when conditional rendering should add or remove DOM elements.
- Use `x-model` for straightforward form state binding.
- Use `x-text` for rendering text values safely.
- Prefer `x-on` or its shorthand @ for event handling.
- Use `x-bind` or its shorthand : for dynamic attributes. Inside Cotton component tags, use `::` for Alpine's `:` shorthand so Cotton does not treat it as a dynamic prop (see section 15).
- Use `x-cloak` when necessary to prevent uninitialized content from briefly appearing before Alpine.js starts.
- Keep expressions short and readable.
- Extract non-trivial logic into component methods instead of writing complex inline expressions.
- Avoid duplicating the same state across multiple components.
- Avoid unnecessary global stores. Use Alpine.store() only when state genuinely needs to be shared across independent components.
- Avoid manipulating the DOM manually when Alpine.js directives already provide the required behavior.

### Component design

- Keep component state and methods close to the markup they control.
- Use meaningful state and method names.
- Avoid large `x-data` objects containing unrelated functionality.
- Use `x-init` only when initialization is genuinely needed, not as a general-purpose place for unrelated side effects.
- Prefer declarative behavior over manually registering listeners.
- Clean up event listeners, subscriptions, and other resources when custom JavaScript creates them and their lifetime is limited.
- Avoid adding abstractions for components used only once unless they improve clarity or maintainability.
- Extract reusable components when duplication is substantial and the shared behavior is genuinely the same.
- Follow the project's established approach for reusable Alpine.js components and custom directives.

### Integration with Django and HTMX

- Let Django remain the source of truth for persisted application data, permissions, and business rules.
- Use Alpine.js for temporary client-side state, not as an authorization mechanism.
- Use HTMX for server requests and HTML replacement when that is simpler than writing custom JavaScript.
- Use Alpine.js to coordinate local interactions around HTMX elements when necessary.
- Keep responsibilities distinct: Alpine.js manages local UI behavior; HTMX coordinates HTTP requests and server-rendered updates.
- Do not introduce competing state-management mechanisms without a clear need.
- Verify that Alpine.js state remains correct after HTMX swaps replace or remove relevant DOM elements.
- Use appropriate HTMX lifecycle events or Alpine.js integration patterns when components must initialize or clean up around DOM updates.
- Avoid custom event bridges between Alpine.js and HTMX unless they solve a real integration problem.
- Ensure dynamically inserted elements initialize correctly under the project's Alpine.js version and configuration.

### Security

- Never treat client-side state or visibility as a security boundary.
- Enforce authorization and validate all untrusted input on the Django side.
- Prefer x-text over x-html for untrusted values.
- Never pass untrusted user input into executable Alpine.js expressions.
- Avoid constructing executable JavaScript from server-provided values.
- Do not disable framework security protections to make dynamic content work.
- Be cautious when rendering user-generated HTML or integrating third-party scripts.
- Follow the project's Content Security Policy requirements and use compatible Alpine.js configuration where strict policies apply.

### Performance and accessibility

- Keep reactive state small and avoid unnecessary watchers or effects.
- Avoid expensive computations in frequently evaluated template expressions.
- Prefer CSS transitions or Alpine.js transition directives only when they improve usability.
- Ensure interactive elements use appropriate semantic HTML.
- Use buttons for actions and links for navigation.
- Provide accessible names, keyboard interaction, visible focus states, and appropriate ARIA attributes.
- Manage focus correctly when opening dialogs or replacing interactive content.
- Ensure hidden content is not inadvertently exposed to keyboard navigation or assistive technologies.
- Do not rely on hover-only interactions.

### Testing

- Test complex client-side behavior independently when practical.
- Add browser-level tests for critical interactions, especially dialogs, multi-step forms, dynamic validation, and Alpine.js/HTMX coordination.
- Verify initial state, state transitions, and edge cases.
- Test behavior after HTMX swaps when component initialization or cleanup is relevant.
- Test keyboard navigation and accessibility for interactive components.
- Avoid brittle tests that depend on Alpine.js implementation details rather than observable behavior.
- Keep business-rule tests on the Django side even when Alpine.js provides immediate client-side feedback.

## 15. Django Cotton Development Practices

Use [Django Cotton](https://django-cotton.com/) for reusable UI components defined in single template files, without Python boilerplate for presentational markup. Cotton compiles to native Django template tags and stays fully interoperable with Django templates, HTMX, and Alpine.js.

### Core principles

- Prefer Cotton components for reusable UI over `{% include %}` when you need slots or rich nested content, over custom template tags that only wrap HTML, or over copying the same markup in multiple templates.
- One component is one template file under `cotton/`; keep presentation and markup in templates and business rules in views, models, and services.
- Components are ordinary Django templates. Use standard DTL features inside them, and compose them with HTMX fragments and Alpine directives where appropriate.
- Use HTML-style **c-tags** as the project default (`<c-card>`, `<c-vars />`, `<c-slot>`). Native `{% cotton %}` / `{% cotton:vars %}` tags are equivalent but secondary; reach for them only when c-tags are impractical.
- Do not use Cotton as a substitute for server-side validation, authorization, or security.

### File layout and naming

- Place components in `templates/cotton/` at the app level (`apps/<app>/templates/cotton/`) or project level (`templates/cotton/`). Cotton searches app template directories and the project templates directory (see `COTTON_BASE_DIR` and `BASE_DIR` in [configuration](https://django-cotton.com/docs/configuration)).
- Map tag names to paths with dots as folders: `<c-forms.input />` → `cotton/forms/input.html`.
- By default, hyphenated tag names use snake_case filenames (`<c-my-button />` → `cotton/my_button.html`). Set `COTTON_SNAKE_CASED_NAMES = False` in settings to prefer kebab-case filenames instead.
- A tag may resolve to `cotton/<name>/index.html` when `cotton/<name>.html` does not exist.
- Rename the components directory with `COTTON_DIR` when the project standardizes on a name other than `cotton`.
- If automatic Cotton settings management is insufficient, use `django_cotton.apps.SimpleAppConfig` and configure the Cotton loader and `django_cotton.templatetags.cotton` builtin explicitly per the [quickstart](https://django-cotton.com/docs/quickstart).

### Component API

- Default child content is available as `{{ slot }}`. Use `<c-slot name="...">` for named regions; reference them as variables (`{{ header }}`) and guard optional slots with `{% if header %}`.
- Declare component-owned attributes at the top with a single `<c-vars />`. Declared keys are removed from `{{ attrs }}` and become template variables, with optional defaults.
- Pass through HTML attributes on primitives (inputs, buttons, links) with `{{ attrs }}` on the target element.
- String attributes use quoted values. Dynamic (non-string) values use a leading colon: `:today="today"`, `:options="['a', 'b']"`, `:required="field.required"`. Remember that `:attr="today"` passes the variable; `attr="{{ today }}"` passes a rendered string.
- Boolean attributes may be bare (`required`) for literal `True`, or dynamic (`:required="field.required"`). In `{{ attrs }}`, `False` and `None` omit the attribute.
- Merge parent `class` values with component defaults using `class:merge="btn btn-primary"` on `<c-vars />`, not by replacing classes manually.
- Escape Alpine's `x-bind` colon shorthand on Cotton tags with `::` (for example `::class="open ? 'active' : ''"`) so Cotton does not interpret `:` as a dynamic attribute.
- Merge attribute dictionaries from views or wrappers with `:attrs="widget_attrs"`.
- Use `<c-component :is="name" />` only when the component name is determined at render time.
- Use the `only` flag on a component tag for full context isolation (no parent context and no context processors). For project-wide isolation that still exposes context processor output (`request`, `user`, `messages`, and similar), consider `COTTON_ISOLATE_BY_DEFAULT`. Prefer explicit attributes over relying on parent template variables.

### Integration with HTMX and Alpine.js

- HTMX responses may render Cotton components; no separate client build step is required.
- After HTMX swaps insert markup that includes Alpine `x-data` or Cotton UI behavior, follow section 14 so new DOM initializes correctly.
- Place Alpine directives inside Cotton component templates when local interactivity belongs with that UI piece, following the [Alpine.js tutorial patterns](https://django-cotton.com/docs/alpine-js).

### When not to use Cotton

- Page-level layout skeletons remain `{% extends %}` and `{% block %}`.
- One-off markup with no reuse can stay inline in a view template.

### Security

- Apply the same escaping rules as for Django templates. Slot content is rendered safely; do not use `|safe` or `mark_safe()` on untrusted input.
- Passing data into component attributes does not validate or authorize it. Enforce rules in Django before rendering.

### Testing

- Test components through view or template rendering with the Django test client or template tests.
- Assert observable HTML structure and content, not Cotton implementation details.
- When using `only` or isolation settings, pass explicit attributes in tests instead of assuming parent context leaks in.

## 16. Django Cotton UI Development Practices

[Django Cotton UI](https://django-cotton.com/ui) is an optional kit of accessible, themeable components built on Cotton with Alpine.js 3 and Tailwind CSS 4. Use it for standard controls before reimplementing the same patterns by hand.

### Core principles

- Prefer kit components (`<c-ui.button>`, `<c-ui.card>`, `<c-ui.dialog>`, `<c-ui.input>`, and similar) when they fit the requirement. Customize with props, named slots, and theme tokens rather than copying kit markup.
- Treat the kit as presentation and client-side interaction only. Django remains responsible for persistence, validation, and authorization.
- Consult the [component documentation](https://django-cotton.com/ui) for props, slots, and examples for each primitive.

### Django setup

- Add `"django_cotton"` before `"django_cotton_ui"` in `INSTALLED_APPS`. Order matters.
- In the base layout, use `{% load static %}`, link `django_cotton_ui/cotton-ui.css`, and optionally override design tokens in a `<style>` block with `:root` and `.dark` after the stylesheet link.
- Load scripts with `defer` in this order: `django_cotton_ui/cotton-ui.min.js`, then `@alpinejs/collapse`, then `@alpinejs/focus`, then Alpine.js 3 core. The kit bundle registers on `alpine:init` and must run before Alpine core.
- Run `collectstatic` in production so packaged kit assets are served like other static files.

Required Alpine plugins for kit components:

- `@alpinejs/collapse` — accordion, collapse, navbar mobile menu, navlist groups.
- `@alpinejs/focus` — focus trapping and keyboard navigation in dialogs, drawers, dropdowns, menus, select, popover, and calendar.

### Styling integration paths

Choose one approach for the project and document it in README.md when wiring the frontend.

**Precompiled kit assets (no Tailwind build for the kit):** Link `cotton-ui.css` and the script bundle from the installed package. Brand via `:root` / `.dark` CSS variable overrides in the base template.

**Custom Tailwind build:** Before each Tailwind build, run `python manage.py cotton_ui_sources` to generate `cotton-ui.sources.css` (tokens, dark variant, and inline class list). `@import` that file into the project's CSS entrypoint and `@source` project templates (for example `**/templates/**/*.html`). Do not rely on `@source` scanning the virtualenv package path. Override kit branding with `:root` / `.dark` variable blocks, not `@theme`, for kit token overrides (`@theme` loses to baked-in kit values). Wire `cotton_ui_sources` as a prebuild step in npm scripts, Makefile, or CI so upgrades stay in sync.

### Theming

- Follow the [theming guide](https://django-cotton.com/ui/theming). Override accent tokens (`--color-accent`, `--color-accent-content`, `--color-accent-foreground`), ink scale (`--color-ink-50` through `--color-ink-950`), surfaces (`--color-bg`, `--surface-level`), and radius (`--radius-control`, `--radius-box`) for light and dark mode.
- Prefer kit utilities in app markup (`text-muted`, `text-ink-*`, `text-accent`, `bg-accent`, `bg-surface`, `border-box-border`, `focus-ring`) so custom UI re-tones with the kit.
- Use `:accent="False"` on kit components when selected or active states should use the ink neutral instead of brand accent.

### Composition patterns

- Overlays (dialog, drawer, popover) typically use named slots such as `trigger`, `header`, `footer`, and default body content. Put triggers in `trigger`; actions in `footer` may call kit helpers like `@click="close()"` for client-side dismissal while HTMX or form posts handle server persistence.
- Match button and input `size` props in forms so controls align visually.

### Integration with Alpine.js and Tailwind CSS

- Do not duplicate Alpine plugin registration or kit `alpine:init` handlers that `cotton-ui.min.js` already provides.
- Ensure Tailwind content detection includes Cotton templates and, when using a custom build, the generated `cotton-ui.sources.css`.

### Security and accessibility

- Keep `@alpinejs/focus` loaded when using interactive kit overlays; do not strip focus management to simplify scripts.
- Server-side validation and error display for `<c-ui.input>` and other form primitives remain mandatory; client-side UX does not replace Django forms validation.

### Testing

- Test pages and HTMX fragments that include `<c-ui.*>` components through Django view tests for structure, permissions, and validation errors.
- Add browser-level tests for critical kit interactions (dialogs, menus, keyboard focus) when server tests alone are insufficient.

## 17. Tailwind CSS Development Practices

Use Tailwind CSS utility classes to build consistent, responsive, maintainable interfaces. Prefer simple utility compositions over unnecessary custom CSS and abstractions.

### Core principles

- **KISS:** Prefer straightforward utility classes over complex styling systems.
- **DRY:** Reuse genuinely shared visual patterns, but do not abstract every repeated class list.
- **Explicit is better than implicit:** Make layout, spacing, responsive behavior, and visual states easy to identify in the markup.
- **Consistency:** Follow the project's design conventions, spacing scale, colors, typography, and component patterns.
- **Readability:** Optimize class lists for developers who need to understand and modify the interface.
- **Accessibility:** Build accessible interfaces from the beginning, including focus states, contrast, keyboard navigation, and semantic HTML.
- **Mobile-first:** Start with sensible defaults for small screens and add responsive overrides when necessary.
- **No premature abstraction:** Introduce reusable components or CSS abstractions only when they provide clear value.

### Utility classes and markup

- Prefer existing Tailwind utility classes over writing custom CSS for standard layout, spacing, typography, colors, borders, and responsive behavior.
- Use semantic HTML elements rather than using CSS classes to compensate for incorrect markup.
- Keep class lists readable and organize them consistently within the project.
- Group related utilities logically when practical: layout, sizing, spacing, typography, colors, borders, effects, and interaction states.
- Use responsive variants such as sm:, md:, lg:, and xl: only when the layout requires them.
- Use state variants such as hover:, focus:, focus-visible:, disabled:, and appropriate ARIA variants.
- Prefer focus-visible: styles for keyboard focus indicators when consistent with the project's interaction design.
- Avoid conflicting utilities whose effects depend on class ordering or Tailwind's conflict-resolution behavior.
- Avoid redundant classes when the same behavior is already provided by another utility or inherited style.
- Avoid excessive arbitrary values such as w-[437px] when an existing design token or standard utility is appropriate.
- Use arbitrary values when they express a legitimate requirement not covered by the design system.
- Avoid !important utilities to override poorly structured styles. Fix the underlying conflict whenever possible.
- Avoid inline style attributes for values that can reasonably be expressed through Tailwind utilities.

### Design consistency

- Use the project's established color palette, spacing scale, typography, border radii, shadows, and breakpoints.
- Prefer existing theme tokens over introducing new colors or arbitrary values.
- Extend the Tailwind theme when a value represents a genuine, reusable design-system concept.
- Avoid introducing multiple near-identical colors, spacing values, or typography scales without a clear design requirement.
- Maintain consistent spacing and alignment across related components.
- Use consistent visual patterns for buttons, forms, alerts, cards, navigation, and other recurring interface elements.
- Preserve existing visual conventions when modifying an established page.
- Do not redesign unrelated parts of the interface as part of a narrowly scoped change.

### Reusable components and duplication

- Reuse existing Django Cotton components, Cotton UI primitives, template partials, or other frontend abstractions when appropriate.
- Extract a reusable component when a repeated UI pattern has a clear, stable purpose and shared behavior.
- Do not create a component solely to avoid repeating a short, obvious class list.
- Do not create abstractions that make simple markup harder to understand.
- Use Django template inheritance and includes to organize shared page structure and repeated markup.
- Keep reusable components configurable through explicit parameters rather than hidden assumptions.
- When a visual pattern must remain consistent across multiple components, centralize its styling through an established project convention.

### Custom CSS

- Use Tailwind utilities first for standard styling.
- Add custom CSS when the requirement cannot be expressed clearly with existing utilities or when a dedicated stylesheet materially improves maintainability.
- Keep custom CSS small, focused, and scoped appropriately.
- Prefer semantic component classes or clearly named selectors for complex reusable styling.
- Avoid recreating Tailwind utilities in custom CSS.
- Avoid broad selectors that unexpectedly affect unrelated pages or components.
- Avoid excessive use of @apply to turn every utility combination into a custom class.
- Use @apply selectively when it improves consistency or integrates with an established component-styling convention.
- Document non-obvious CSS workarounds and browser-specific behavior.
- Remove obsolete CSS when a component has migrated fully to Tailwind utilities.

### Dynamic classes and Django templates

- Keep Tailwind class names statically detectable by the project's build process.
- Do not construct utility class names dynamically when the build tool cannot detect the complete class name.
- Use explicit mappings from known application states to complete class names instead.
- Ensure conditional classes remain readable and handle all supported states.
- Use Django template conditionals to select complete utility classes when appropriate.
- Keep styling decisions separate from business rules.
- Do not use user-provided values directly to construct CSS classes.
- For a finite set of variants, define explicit mappings such as success, warning, and danger to known utility class combinations.
- If classes are selected in Python, keep the mapping explicit, controlled, and documented.
- Ensure templates remain compatible with the project's Tailwind version and template syntax.

Prefer explicit class mappings:

```
{% if status == "success" %}
  <span class="bg-green-100 text-green-800">Success</span>
{% elif status == "warning" %}
  <span class="bg-yellow-100 text-yellow-800">Warning</span>
{% else %}
  <span class="bg-red-100 text-red-800">Error</span>
{% endif %}
```

When several components share the same status styling, consider a reusable template partial or centralized mapping, provided it improves readability and avoids inconsistent variants.

### Responsive design

- Follow a mobile-first approach.
- Use responsive modifiers only when a breakpoint changes the intended layout or presentation.
- Avoid unnecessary breakpoint overrides and redundant utility classes.
- Test layouts at narrow, medium, and wide viewport sizes.
- Prevent horizontal overflow, clipped content, and inaccessible off-screen controls.
- Prefer flexible layouts using grid, flexbox, percentage widths, and appropriate maximum widths over unnecessary fixed dimensions.
- Ensure text, forms, navigation, tables, and dialogs remain usable on small screens.
- Do not hide essential functionality on mobile merely to simplify layout.
- Respect reduced-motion preferences when implementing animated transitions.

### Accessibility and interaction states

- Use semantic elements, such as <button> for actions and <a> for navigation.
- Provide visible focus indicators and sufficient color contrast.
- Do not rely on color alone to communicate errors, success, or other meaningful states.
- Style disabled, loading, hover, active, and focus states consistently.
- Ensure interactive elements have appropriate accessible names.
- Use ARIA attributes when necessary, without duplicating semantics already provided by HTML.
- Do not remove browser focus outlines without providing an accessible alternative.
- Ensure responsive layouts preserve logical reading and keyboard navigation order.
- Keep interactive targets usable on touchscreens.
- Test important interactions using a keyboard and, where appropriate, assistive technology.

### Performance and build configuration

- Use the project's existing Tailwind version and build toolchain.
- Do not upgrade Tailwind or replace the build system without a concrete reason.
- Ensure all relevant Django templates and frontend files are included in Tailwind's source detection configuration, including Cotton templates under `**/templates/**/*.html` and, when using a custom Cotton UI build, the generated `cotton-ui.sources.css` from `manage.py cotton_ui_sources`.
- When using Cotton UI with a custom Tailwind build, prefer kit theme utilities (`text-muted`, `bg-accent`, `bg-surface`, and similar) alongside project utilities so branding stays consistent.
- Follow the configuration conventions for the installed Tailwind version. Do not mix incompatible configuration patterns from different major versions.
- Keep generated CSS out of source control unless the project explicitly requires committed build artifacts.
- Verify production builds include the classes used in templates and dynamically rendered UI.
- Avoid unnecessary JavaScript dependencies for styling requirements.
- Do not disable production CSS optimization without a demonstrated need.
- Keep theme configuration and design tokens centralized where practical.

### Testing and verification

- Verify that modified pages render correctly and preserve existing behavior.
- Test responsive layouts at relevant viewport sizes.
- Check hover, focus, active, disabled, loading, and error states where applicable.
- Verify that conditional and dynamically selected classes appear in production builds.
- Run the project's configured frontend build, linting, and formatting checks when relevant.
- Use browser-based tests or visual regression tests for critical interfaces when available.
- Avoid brittle tests that assert the exact ordering of equivalent CSS utility classes unless ordering is significant.
- Test accessibility and keyboard navigation for important interactive components.
- Update screenshots or visual documentation when the project explicitly maintains them.

## 18. Frontend Responsibility Boundaries

Keep each technology focused on its responsibility.

- **HTML:** Structure, semantics, and native browser behavior.
- **CSS and Tailwind CSS:** Presentation, layout, responsive design, and visual transitions.
- **Django:** Business rules, persistence, authentication, authorization, and server-side validation.
- **Django templates:** Server-side HTML rendering and reusable presentation fragments.
- **Django Cotton:** Reusable UI components in single template files, with slots and attributes.
- **Django Cotton UI:** Pre-built accessible components and design tokens on top of Cotton.
- **HTMX:** HTTP interactions, server-driven updates, and HTML fragment replacement.
- **Alpine.js:** Lightweight client-side state and local interactions.
- **Custom JavaScript:** Only when existing tools cannot express the required behavior clearly.

Do not introduce React, Vue, or another frontend framework for a simple interaction that HTML, Django, HTMX, or Alpine.js can handle adequately.

When Django, Django Cotton, HTMX, Alpine.js, and Tailwind CSS are used together:

- Keep Django as the source of truth for persisted data and business rules.
- Use Cotton (and Cotton UI where appropriate) to compose reusable interface pieces from templates.
- Use HTMX for server communication and server-rendered HTML updates.
- Use Alpine.js for local UI state and client-side interactions.
- Use Tailwind CSS for consistent styling and responsive layouts.
- Keep responsibilities explicit and minimize coupling between technologies.
- Avoid duplicating business logic or maintaining competing sources of truth.
- Introduce custom abstractions only when they make the code simpler to understand and maintain.

## 19. Required Development Workflow

For every task, follow this sequence.

1. **Understand.** Read the relevant code, tests, configuration, and documentation before making changes.
2. **Plan.** Identify the simplest correct solution and any security, database, compatibility, frontend, or migration implications.
3. **Implement.** Make the smallest coherent change that satisfies the requirements.
4. **Test.** Add or update tests, then execute the relevant checks.
5. **Review.** Inspect the diff for correctness, duplication, complexity, security problems, and unintended changes.
6. **Document.** Update README.md, docstrings, comments, or other project documentation when the change warrants it.
7. **Report.** Summarize what changed, what was tested, and anything that remains incomplete or requires attention.

Do not skip steps merely because the change appears small. Scale the depth of the process to the risk and complexity of the change.

## 20. Definition of Done

A task is complete only when all applicable conditions are satisfied.

### General and backend

- [ ] The requested behavior is implemented correctly.
- [ ] The solution is as simple as reasonably possible.
- [ ] Business rules are not unnecessarily duplicated.
- [ ] Dependencies, side effects, and control flow are explicit.
- [ ] Code follows project conventions and is readable.
- [ ] Security and authorization have been considered.
- [ ] Tests cover the new behavior or regression.
- [ ] Relevant checks have been executed and their results are known.
- [ ] Database migrations are included and reviewed when needed.
- [ ] Comments and docstrings are accurate and useful.
- [ ] README.md is updated if developer-facing instructions or project behavior require it.
- [ ] The final diff contains no accidental or unrelated changes.
- [ ] Remaining limitations are communicated honestly.

### HTMX and Alpine.js

- [ ] HTML remains semantic and accessible.
- [ ] Django remains responsible for security and business rules.
- [ ] HTMX endpoints return appropriate status codes and content.
- [ ] Alpine.js state is minimal and scoped appropriately.
- [ ] HTMX swaps do not leave stale state, broken components, or duplicate event handlers.
- [ ] Loading, empty, success, and error states are handled where applicable.
- [ ] CSRF protection and authorization are preserved.
- [ ] Critical interactions have appropriate automated tests.
- [ ] No unnecessary JavaScript dependencies or abstractions were introduced.

### Tailwind CSS

- [ ] Existing design tokens and conventions are reused where appropriate.
- [ ] Utility classes are readable and free of unnecessary duplication or conflicts.
- [ ] Responsive behavior works at relevant viewport sizes.
- [ ] Dynamic class selection uses complete, statically detectable class names where required.
- [ ] Accessibility, focus states, and color contrast have been considered.
- [ ] Custom CSS and arbitrary values are used only when justified.
- [ ] Reusable components are introduced only when they improve maintainability.
- [ ] The production CSS build includes the required utilities.
- [ ] No unrelated visual changes or unnecessary dependencies were introduced.

### Django Cotton and Cotton UI

- [ ] Reusable UI uses Cotton components under `cotton/` with c-tags syntax and `<c-vars />` for claimed props where appropriate.
- [ ] Dynamic attributes, `class:merge`, and `::` for Alpine bindings inside Cotton tags are used correctly.
- [ ] Cotton UI assets and script load order are correct when kit components are used; required Alpine plugins are present.
- [ ] Theming and Tailwind integration match the project's chosen path (precompiled kit CSS or custom build with `cotton_ui_sources`).
- [ ] HTMX fragments render valid component trees; tests cover new or changed templates.

## 21. The Mantras

Keep these principles visible during every implementation and review.

1. **KISS:** The simplest correct solution is usually the best.
2. **DRY:** One authoritative implementation for each shared business rule.
3. **Explicit is better than implicit:** Make behavior understandable without guessing.
4. **Comments:** Explain why; let the code show how.
5. **Tests:** If behavior matters, test it.
6. **Documentation:** If developers need to know it, document it in README.md or the appropriate project documentation.
7. **Security:** Never trust input or assume authorization.
8. **Maintainability:** Write code for the person who will maintain it next.
9. **Evidence:** Measure performance and verify behavior instead of guessing.
10. **Consistency:** Follow existing conventions and design tokens.
11. **Separation of concerns:** Let each technology do its job.
12. **Honesty:** Never claim work is tested, documented, or complete when it is not.

**The ultimate rule:** Prefer boring, explicit, tested, secure, and well-documented code over clever, implicit, duplicated, or unverified code.