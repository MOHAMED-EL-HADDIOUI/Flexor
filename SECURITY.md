# Security Policy

## Reporting Vulnerabilities

If you discover a security vulnerability, please report it responsibly:

1. **Do NOT** open a public GitHub issue
2. Email security concerns to: security@flexor.dev
3. Include description, steps to reproduce, and potential impact
4. Allow 90 days for resolution

## Supported Versions

| Version | Supported |
|---------|-----------|
| 3.0.x | ✅ |
| < 3.0 | ❌ |

## Security Measures

- JWT with 15-minute expiry
- bcrypt password hashing
- Rate limiting (100 req/min)
- Input validation via Pydantic
- SQL injection prevention (SQLAlchemy ORM)
- XSS prevention (React auto-escaping)
- CORS configuration
- Environment-based secrets

## Dependencies

- Regular dependency updates
- Automated vulnerability scanning via GitHub Actions
- Pinned critical dependency versions
