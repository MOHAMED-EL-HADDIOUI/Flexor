# Contributing to Flexor

Thank you for your interest in contributing to Flexor!

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch
4. Make your changes
5. Run tests
6. Submit a pull request

## Development Setup

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
alembic upgrade head

# Frontend
cd frontend
npm install
npm run dev
```

## Code Standards

### Python
- Follow PEP 8
- Use type hints
- Use dataclasses for data structures
- Run ruff/black/isort before committing

### TypeScript/React
- Use TypeScript strict mode
- Follow ESLint rules
- Use Prettier for formatting
- Component files in PascalCase

## Testing

```bash
# Backend
cd backend
python -m pytest tests/

# Frontend
cd frontend
npm run build
```

## Pull Request Process

1. Update documentation if needed
2. Add tests for new features
3. Ensure all tests pass
4. Update CHANGELOG.md
5. Request review

## Code of Conduct

Be respectful, inclusive, and professional.
