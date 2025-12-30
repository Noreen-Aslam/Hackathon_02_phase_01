# Agent Integration Guide

**Purpose**: Guide for integrating and using Reusable Intelligence agents and skills

**Category**: Developer Documentation

**Version**: 1.0

**Status**: Production Ready

---

## Overview

This guide provides comprehensive instructions for integrating and using the Reusable Intelligence system in your Spec-Driven Development workflow. Whether you're using subagents, skills, or both, this guide will help you get started quickly.

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Subagent Usage](#subagent-usage)
4. [Skill Usage](#skill-usage)
5. [Workflow Integration](#workflow-integration)
6. [Best Practices](#best-practices)
7. [Troubleshooting](#troubleshooting)
8. [Advanced Topics](#advanced-topics)

---

## Quick Start

### 5-Minute Feature Generation

Generate a complete feature (spec → tasks → code → tests) in 5 minutes:

```python
from evolution_todo.agents import SpecGeneratorAgent, TaskBreakdownAgent, TestWriterAgent
from evolution_todo.skills import CodeGeneratorSkill

# 1. Generate specification
spec_agent = SpecGeneratorAgent()
spec = spec_agent.generate(
    description="Users can filter todos by status (pending, completed, cancelled)",
    feature_id="F-P1-006",
    phase="I"
)

# 2. Break down into tasks
task_agent = TaskBreakdownAgent()
tasks = task_agent.generate(
    spec_path=spec.file_path,
    feature_id="F-P1-006",
    phase="I"
)

# 3. Generate code
code_skill = CodeGeneratorSkill()
for task in tasks:
    code = code_skill.execute(
        task=task.to_dict(),
        context={"language": "python"}
    )
    write_to_file(task.file_path, code.code.content)

# 4. Generate tests
test_agent = TestWriterAgent()
tests = test_agent.generate(
    spec_path=spec.file_path,
    code_path="src/todo_cli.py",
    feature_id="F-P1-006"
)

print("[SUCCESS] Feature complete: F-P1-006")
print(f"  Spec: {spec.file_path}")
print(f"  Tasks: {len(tasks)} tasks")
print(f"  Tests: {tests.test_count} test cases")
```

**Time**: ~5 minutes
**Output**: Complete, tested feature ready to deploy

---

## Installation

### Prerequisites

- Python 3.11 or higher
- Claude API access (for AI-powered generation)
- Git (for version control)

### Install from Source

```bash
# Clone repository
git clone <repository-url>
cd evolution-of-todo

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Verify Installation

```bash
python -c "from evolution_todo.agents import SpecGeneratorAgent; print('OK')"
```

---

## Subagent Usage

### Spec-Generator Subagent

**Purpose**: Generate complete specifications from natural language

**Basic Usage**:
```python
from evolution_todo.agents import SpecGeneratorAgent

agent = SpecGeneratorAgent()

spec = agent.generate(
    description="Users can export todos to CSV format with all fields",
    feature_id="F-P2-010",
    phase="II"
)

# Save specification
with open(spec.file_path, 'w') as f:
    f.write(spec.content)

print(f"[OK] Generated: {spec.file_path}")
print(f"     Word count: {spec.metadata.word_count}")
print(f"     Quality: {spec.validation.quality_score:.0%}")
```

**Advanced Usage** (with options):
```python
spec = agent.generate(
    description="Users can export todos to CSV",
    feature_id="F-P2-010",
    phase="II",
    priority="high",
    related_features=["F-P2-001", "F-P2-005"],
    template="integration",
    validation_level="strict"
)
```

**With User Feedback**:
```python
# Initial generation
spec = agent.generate(description="Users can search todos")

# User reviews and provides feedback
feedback = "Add support for fuzzy search and regex patterns"

# Regenerate with feedback
refined_spec = agent.generate(
    description=f"Users can search todos using fuzzy search and regex. {feedback}",
    feature_id=spec.metadata.feature_id,
    phase=spec.metadata.phase
)
```

---

### Task-Breakdown Subagent

**Purpose**: Convert specifications into granular tasks

**Basic Usage**:
```python
from evolution_todo.agents import TaskBreakdownAgent

agent = TaskBreakdownAgent()

tasks = agent.generate(
    spec_path="specs/features/phase-I/F-P1-006-filter-todos.md",
    feature_id="F-P1-006",
    phase="I"
)

# Save tasks
with open(tasks.file_path, 'w') as f:
    f.write(tasks.to_markdown())

print(f"[OK] Generated {len(tasks)} tasks")
print(f"     Estimated time: {tasks.estimated_hours:.1f} hours")
```

**Advanced Usage** (with dependencies):
```python
tasks = agent.generate(
    spec_path="specs/features/phase-I/F-P1-003-update-todo.md",
    feature_id="F-P1-003",
    phase="I",
    related_tasks=[
        "specs/tasks/phase-I-F000-tasks.md",  # Foundation tasks
        "specs/tasks/phase-I-F001-tasks.md"   # Create tasks
    ],
    complexity_target="low",
    max_files_per_task=3
)

# Check dependencies
print(f"Critical path: {len(tasks.critical_path_tasks)} tasks")
print(f"Parallel groups: {len(tasks.parallel_task_groups)}")
```

**Validate Dependencies**:
```python
# Check for circular dependencies
validation = tasks.validate_dependencies()

if validation.has_circular_dependencies:
    print("[ERROR] Circular dependencies found:")
    for cycle in validation.cycles:
        print(f"  {' → '.join(cycle)}")
else:
    print("[OK] No circular dependencies")
```

---

### Test-Writer Subagent

**Purpose**: Generate comprehensive test suites

**Basic Usage**:
```python
from evolution_todo.agents import TestWriterAgent

agent = TestWriterAgent()

tests = agent.generate(
    spec_path="specs/features/phase-I/F-P1-001-create-todo.md",
    code_path="src/todo_cli.py",
    feature_id="F-P1-001"
)

# Save tests
with open(tests.file_path, 'w') as f:
    f.write(tests.content)

print(f"[OK] Generated {tests.test_count} tests")
print(f"     Coverage: {tests.coverage.coverage_percentage:.0f}%")
```

**Advanced Usage** (with options):
```python
tests = agent.generate(
    spec_path="specs/features/phase-I/F-P1-001-create-todo.md",
    code_path="src/todo_cli.py",
    feature_id="F-P1-001",
    test_framework="pytest",
    coverage_target=90,
    include_integration=True,
    include_edge_cases=True,
    use_parametrize=True
)

# Review test categories
print(f"Happy path: {tests.test_categories.happy_path} tests")
print(f"Edge cases: {tests.test_categories.edge_cases} tests")
print(f"Error cases: {tests.test_categories.error_cases} tests")
print(f"Integration: {tests.test_categories.integration} tests")
```

**Generate for Multiple Features**:
```python
features = ["F-P1-001", "F-P1-002", "F-P1-003", "F-P1-004", "F-P1-005"]

for feature_id in features:
    tests = agent.generate(
        spec_path=f"specs/features/phase-I/{feature_id}-*.md",
        code_path="src/todo_cli.py",
        feature_id=feature_id
    )
    save_tests(tests)
```

---

## Skill Usage

### Spec-Create Skill

**Purpose**: Generate specifications (composable skill)

**Standalone Usage**:
```python
from evolution_todo.skills import SpecCreateSkill

skill = SpecCreateSkill()

result = skill.execute(
    feature_description="Users can update their profile picture",
    context={
        "phase": "II",
        "feature_id": "F-P2-015",
        "template_type": "ui"
    },
    output_format="markdown"
)

# Check validation
if result.validation.is_valid:
    print(f"[OK] Spec generated: {result.metadata.word_count} words")
else:
    print(f"[ERROR] Validation failed: {result.validation.issues}")
```

**Composed in Subagent**:
```python
class CustomSpecGenerator:
    def __init__(self):
        self.spec_skill = SpecCreateSkill()

    def generate_with_diagrams(self, description):
        # Use skill
        result = self.spec_skill.execute(
            feature_description=description,
            context={"feature_id": "F-P2-020"}
        )

        # Add custom processing
        result = self.add_sequence_diagrams(result)
        result = self.add_architecture_diagrams(result)

        return result
```

---

### Task-Generate Skill

**Purpose**: Break down specs into tasks (composable skill)

**Standalone Usage**:
```python
from evolution_todo.skills import TaskGenerateSkill

skill = TaskGenerateSkill()

result = skill.execute(
    specification_path="specs/features/phase-I/F-P1-006-filter-todos.md",
    feature_id="F-P1-006",
    context={"phase": "I"},
    options={
        "complexity_target": "low",
        "include_tests": True
    }
)

# Access tasks
for task in result.tasks:
    print(f"{task.task_id}: {task.title}")
    print(f"  Dependencies: {task.dependencies}")
    print(f"  Estimated: {task.estimated_minutes} minutes")
```

---

### Code-Generator Skill

**Purpose**: Generate production code from tasks

**Standalone Usage**:
```python
from evolution_todo.skills import CodeGeneratorSkill

skill = CodeGeneratorSkill()

task = {
    "task_id": "T-P1-F001-001",
    "title": "Implement create_todo() function",
    "acceptance_criteria": [
        "Function has type hints and docstring",
        "Validates title and description"
    ],
    # ... other task fields
}

result = skill.execute(
    task=task,
    context={
        "language": "python",
        "language_version": "3.11"
    },
    options={
        "include_docstrings": True,
        "include_type_hints": True
    }
)

# Check quality
print(f"Lines of code: {result.quality_metrics.lines_of_code}")
print(f"Type hint coverage: {result.quality_metrics.type_hint_coverage:.0%}")
print(f"Docstring coverage: {result.quality_metrics.docstring_coverage:.0%}")

# Use the code
print(result.code.content)
```

---

### Test-Writer Skill

**Purpose**: Generate test suites (composable skill)

**Standalone Usage**:
```python
from evolution_todo.skills import TestWriterSkill

skill = TestWriterSkill()

result = skill.execute(
    source={
        "specification_path": "specs/features/phase-I/F-P1-001-create-todo.md",
        "code_path": "src/todo_cli.py",
        "feature_id": "F-P1-001"
    },
    context={
        "test_framework": "pytest",
        "coverage_target": 80
    },
    options={
        "include_integration": True,
        "use_parametrize": True
    }
)

# Review coverage
print(f"Acceptance criteria covered: {result.coverage.acceptance_criteria_covered}/{result.coverage.acceptance_criteria_total}")
print(f"Coverage: {result.coverage.coverage_percentage:.0f}%")

# Save tests
with open(result.metadata.test_file_path, 'w') as f:
    f.write(result.tests.content)
```

---

### Validation Skill

**Purpose**: Validate artifacts for quality

**Standalone Usage**:
```python
from evolution_todo.skills import ValidationSkill

skill = ValidationSkill()

# Validate specification
with open("specs/features/phase-I/F-P1-001-create-todo.md") as f:
    spec_content = f.read()

result = skill.execute(
    artifact={
        "type": "specification",
        "content": spec_content,
        "metadata": {"feature_id": "F-P1-001"}
    },
    context={"validation_level": "standard"}
)

# Check results
if result.validation.is_valid:
    print(f"[OK] Quality score: {result.validation.quality_score:.0%}")
else:
    print(f"[ERROR] {len(result.results.critical_issues)} critical issues:")
    for issue in result.results.critical_issues:
        print(f"  - {issue.description}")
        print(f"    Fix: {issue.suggestion}")
```

---

## Workflow Integration

### Complete Feature Workflow

**Scenario**: Generate a complete feature from scratch

```python
from evolution_todo.agents import SpecGeneratorAgent, TaskBreakdownAgent, TestWriterAgent
from evolution_todo.skills import CodeGeneratorSkill, ValidationSkill

def implement_feature(description, feature_id, phase):
    """Complete workflow: description → deployed feature."""

    validator = ValidationSkill()

    # Step 1: Generate & validate spec
    print("[1/5] Generating specification...")
    spec_agent = SpecGeneratorAgent()
    spec = spec_agent.generate(description, feature_id, phase)

    spec_validation = validator.execute(
        artifact={"type": "specification", "content": spec.content}
    )
    assert spec_validation.validation.is_valid, "Spec validation failed"

    # Step 2: Generate & validate tasks
    print("[2/5] Breaking down into tasks...")
    task_agent = TaskBreakdownAgent()
    tasks = task_agent.generate(spec.file_path, feature_id, phase)

    task_validation = validator.execute(
        artifact={"type": "task_breakdown", "content": tasks.to_markdown()}
    )
    assert task_validation.validation.is_valid, "Task validation failed"

    # Step 3: Generate & validate code
    print("[3/5] Generating code...")
    code_skill = CodeGeneratorSkill()
    all_code = []

    for task in tasks:
        code = code_skill.execute(task=task.to_dict(), context={"language": "python"})

        code_validation = validator.execute(
            artifact={"type": "code", "content": code.code.content}
        )
        assert code_validation.validation.is_valid, f"Code validation failed for {task.task_id}"

        all_code.append(code)
        write_code_to_file(task.file_path, code.code.content)

    # Step 4: Generate & validate tests
    print("[4/5] Generating tests...")
    test_agent = TestWriterAgent()
    tests = test_agent.generate(spec.file_path, "src/todo_cli.py", feature_id)

    test_validation = validator.execute(
        artifact={"type": "test", "content": tests.content}
    )
    assert test_validation.validation.is_valid, "Test validation failed"

    # Step 5: Run tests
    print("[5/5] Running tests...")
    test_result = run_pytest(tests.file_path)
    assert test_result.passed == tests.test_count, "Tests failed"

    print(f"[SUCCESS] Feature {feature_id} complete!")
    return {
        "spec": spec,
        "tasks": tasks,
        "code": all_code,
        "tests": tests
    }

# Usage
result = implement_feature(
    description="Users can sort todos by created date, title, or status",
    feature_id="F-P1-007",
    phase="I"
)
```

---

### CI/CD Integration

**Scenario**: Automated validation in GitHub Actions

```yaml
name: Validate with Reusable Intelligence

on: [push, pull_request]

jobs:
  validate-specs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -e .

      - name: Validate Specifications
        run: |
          python -m evolution_todo.cli validate \
            --type specification \
            --path "specs/features/**/*.md" \
            --level strict \
            --fail-on-warnings

      - name: Validate Code
        run: |
          python -m evolution_todo.cli validate \
            --type code \
            --path "src/**/*.py" \
            --level standard

      - name: Validate Tests
        run: |
          python -m evolution_todo.cli validate \
            --type test \
            --path "tests/**/*.py" \
            --level standard

  auto-generate-tests:
    needs: validate-specs
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Generate Missing Tests
        run: |
          python scripts/auto_generate_tests.py

      - name: Create Pull Request
        if: steps.generate.outputs.changes == 'true'
        uses: peter-evans/create-pull-request@v5
        with:
          title: "Auto-generated tests for new features"
          body: "Tests generated by Test-Writer Agent"
```

---

## Best Practices

### 1. Always Validate

```python
# ✅ GOOD - validate after generation
spec = spec_generator.generate(description)
validation = validator.execute(artifact={"type": "specification", "content": spec.content})

if not validation.validation.is_valid:
    # Handle issues
    fix_issues(validation.results.critical_issues)

# ❌ BAD - skip validation
spec = spec_generator.generate(description)
# Proceed without validation
```

---

### 2. Use Appropriate Validation Levels

```python
# For critical features (user auth, payments)
validation = validator.execute(
    artifact=artifact,
    context={"validation_level": "strict"}
)

# For standard features
validation = validator.execute(
    artifact=artifact,
    context={"validation_level": "standard"}
)

# For early drafts / prototypes
validation = validator.execute(
    artifact=artifact,
    context={"validation_level": "lenient"}
)
```

---

### 3. Leverage Composition

```python
# ✅ GOOD - compose skills for complex workflows
def generate_complete_feature(description):
    spec = spec_skill.execute(description)
    validation = validation_skill.execute(spec)
    tasks = task_skill.execute(spec)
    code = [code_skill.execute(t) for t in tasks]
    tests = test_skill.execute(spec, code)
    return {"spec": spec, "tasks": tasks, "code": code, "tests": tests}

# ❌ BAD - manual coordination
spec = spec_skill.execute(description)
# ... manually save, load, process each step
```

---

### 4. Track Traceability

```python
# Ensure all code has task ID comments
for code_file in generated_code_files:
    validation = validator.execute(
        artifact={"type": "code", "content": open(code_file).read()},
        options={"check_traceability": True}
    )

    if validation.traceability.missing_references:
        print(f"[WARNING] {code_file} missing task IDs:")
        for ref in validation.traceability.missing_references:
            print(f"  - {ref}")
```

---

## Troubleshooting

### Common Issues

**Issue 1: Validation Fails**

```python
# Problem: Spec validation fails with critical issues
spec = spec_generator.generate(description)
validation = validator.execute(artifact={"type": "specification", "content": spec.content})
# validation.validation.is_valid == False

# Solution: Refine with feedback
for issue in validation.results.critical_issues:
    print(f"Issue: {issue.description}")
    print(f"Fix: {issue.suggestion}")

# Regenerate with more context
refined_spec = spec_generator.generate(
    description=f"{description}\n\nRequirements:\n{format_issues_as_requirements(validation.results)}"
)
```

**Issue 2: Circular Dependencies**

```python
# Problem: Task breakdown has circular dependencies
tasks = task_generator.generate(spec_path, feature_id)
# tasks.validation.has_circular_dependencies == True

# Solution: Manually fix or regenerate
if tasks.validation.has_circular_dependencies:
    print("[ERROR] Circular dependencies found:")
    print(tasks.validation.cycles)

    # Option 1: Fix manually
    fixed_tasks = manually_fix_dependencies(tasks)

    # Option 2: Regenerate with different complexity target
    tasks = task_generator.generate(
        spec_path,
        feature_id,
        options={"complexity_target": "medium"}  # Larger tasks = fewer dependencies
    )
```

**Issue 3: Low Test Coverage**

```python
# Problem: Generated tests don't cover all acceptance criteria
tests = test_writer.generate(spec_path, code_path, feature_id)
# tests.coverage.coverage_percentage < 80

# Solution: Regenerate with higher target
tests = test_writer.generate(
    spec_path,
    code_path,
    feature_id,
    coverage_target=90,
    include_edge_cases=True,
    include_integration=True
)
```

---

## Advanced Topics

### Custom Subagents

**Create your own subagent**:

```python
from evolution_todo.agents import SubAgent
from evolution_todo.skills import SpecCreateSkill, ValidationSkill

class CustomSpecGenerator(SubAgent):
    def __init__(self):
        self.spec_skill = SpecCreateSkill()
        self.validation_skill = ValidationSkill()

    def generate(self, description, feature_id, phase):
        # Generate spec
        spec = self.spec_skill.execute(
            feature_description=description,
            context={"feature_id": feature_id, "phase": phase}
        )

        # Custom processing
        spec = self.add_custom_sections(spec)
        spec = self.generate_diagrams(spec)

        # Validate
        validation = self.validation_skill.execute(
            artifact={"type": "specification", "content": spec.specification.content}
        )

        # Refine if needed
        while not validation.validation.is_valid:
            spec = self.refine(spec, validation.results.critical_issues)
            validation = self.validation_skill.execute(
                artifact={"type": "specification", "content": spec.specification.content}
            )

        return spec

# Usage
agent = CustomSpecGenerator()
spec = agent.generate("Users can ...", "F-P2-020", "II")
```

---

## Conclusion

The Reusable Intelligence system provides powerful tools for automating Spec-Driven Development:

✓ **Subagents**: High-level autonomous agents
✓ **Skills**: Composable, reusable capabilities
✓ **Validation**: Built-in quality assurance
✓ **Workflows**: Complete automation from spec to deployment

**Get Started**: Try the [Quick Start](#quick-start) example

**Learn More**: Read the [Reusable Intelligence Patterns](./reusable-intelligence-patterns.md)

**Support**: Report issues on GitHub

---

**Version**: 1.0
**Last Updated**: 2025-12-29
**Status**: Production Ready
