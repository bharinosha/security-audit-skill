<p align="center">
  <a href="https://bharinosha.github.io/security-audit-skill/"><img src="docs/assets/banner.svg" alt="security-audit-skill" width="100%"></a>
</p>

<p align="center"><a href="https://bharinosha.github.io/security-audit-skill/"><b>⬆ Essential Tutorial Docs</b></a></p>

<div align="center">

# security-audit-skill

**Six-stage adversarial-verification security audit framework**

🔥 **security-audit-skill** — 6-phase adversarial-verification audit for coding agents

[![Version](https://img.shields.io/badge/version-v1.0.0-2f81f7?style=flat-square)](https://github.com/bharinosha/security-audit-skill/releases)
[![License](https://img.shields.io/badge/license-MIT-f59e0b?style=flat-square)](LICENSE)
[![keyword](https://img.shields.io/badge/keyword-security-audit-skill-7c3aed?style=flat-square)](https://github.com/bharinosha/security-audit-skill)
[![Telegram](https://img.shields.io/badge/Telegram-DHSpojia-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/DHSpojia)

</div>

---

## What security-audit-skill does

A coding-agent skill that turns your agent into a security auditor.

It reads the whole codebase first, then reviews every change in CI against that baseline. When something needs proof, it escalates to a six-phase workflow — each phase isolated in a sandbox — that tries to actually reproduce the finding before it lands in the report.

## Quick start

```bash
git clone https://github.com/bharinosha/security-audit-skill
cd security-audit-skill
python -m security_audit_skill --path ./src
```

## FAQ

**What is security-audit-skill?** — A coding-agent skill that audits a codebase, reviews changes and verifies findings in a sandbox.
**How many phases?** — Six.
**Does it report unverified issues?** — No — findings must be reproduced first.
**Does it fit CI?** — Yes.
**Is it free?** — Yes, MIT.

## License

MIT
