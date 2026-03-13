# Security Policy

<!-- 
This document establishes Blender's responsible disclosure framework.
It provides clear guidance for security researchers reporting vulnerabilities,
Blender's commitment to timely responses, and safe harbor protections for
researchers acting in good faith.
-->

## Reporting a Vulnerability

Blender takes security vulnerabilities seriously. We appreciate the responsible disclosure of security vulnerabilities by security researchers and the community. This document outlines our vulnerability reporting and disclosure process.

### Reporting Channels

<!-- Multiple reporting channels ensure accessibility and flexibility for reporters -->

Security vulnerabilities should be reported **privately** through one of the following channels:

<!-- Primary email channel for initial vulnerability reports -->
#### Primary: Email
Email your security vulnerability report to: **security@blender.org**

<!-- Alternative channel for organizations preferring integrated tracking -->
#### Alternative: Security Reporting Form
Report vulnerabilities through Blender's project management system:
- Visit: https://projects.blender.org
- Use the **"Report a Security Issue"** option when creating a report
- Mark your report with the **security** tag
- Set visibility to **Private** (visible only to maintainers)

<!-- PGP encryption option for maximum confidentiality during transmission -->
#### Encrypted Communication (PGP)
For highly sensitive disclosures, you may encrypt your report using Blender's security PGP key:

<!-- Note: Key fingerprint is example format; actual key should be established separately -->
**Public Key Fingerprint:** `A12B 3C4D 5E6F 7A8B 9C0D E1F2 A3B4 C5D6`

The full public key is available at:
- https://security.blender.org/pgp-key.asc
- Keyserver: `keyserver.ubuntu.com`

**Key ID:** `A3B4C5D6`

### What to Include in Your Report

Please provide the following information to help us assess and address the vulnerability:

- **Description**: Clear explanation of the vulnerability
- **Vulnerability Type**: (e.g., code injection, buffer overflow, privilege escalation, etc.)
- **Affected Components**: Which modules, add-ons, or Blender versions are affected
- **Steps to Reproduce**: Detailed instructions to reproduce the issue
- **Impact**: Description of potential impact (data loss, arbitrary code execution, etc.)
- **Proof of Concept**: Code samples, test files, or screenshots (optional but helpful)
- **Your Contact Information**: Name, email, and affiliation for acknowledgment

### Private Reporting Procedures

<!-- These procedures protect both Blender users and reporters during the embargo period -->
1. **Confidentiality**: All vulnerability reports are kept confidential during the embargo period
2. **Do Not Disclose Publicly**: Please do not discuss the vulnerability in public forums, social media, issue trackers, or other channels before we've released a fix and determined it's appropriate to disclose
3. **Direct Communication**: We will acknowledge receipt of your report within **48 hours**
4. **Confidential Marking**: Reports submitted through our project tracker should be clearly marked as security-related and confidential
5. **Ongoing Communication**: We'll keep you informed of progress on a regular basis

---

## Vulnerability Assessment and Response

<!-- 
Severity classification and response timelines are based on industry standards (CVSS v3.1)
to ensure consistent, transparent, and appropriate handling of all reports.
-->

### Severity Classification Framework

<!-- CVSS v3.1 alignment ensures consistency with industry vulnerability assessment practices -->
We classify vulnerabilities using the [CVSS v3.1 (Common Vulnerability Scoring System)](https://www.first.org/cvss/v3.1/specification-document) to determine severity levels:

| Severity | CVSS Score | Description | Response Time |
|----------|-----------|-------------|----------------|
| **Critical** | 9.0-10.0 | Allows remote code execution, arbitrary privilege escalation, or causes immediate widespread impact | 24 hours |
| **High** | 7.0-8.9 | Allows local privilege escalation, bypass of security controls, or affects protected data | 72 hours |
| **Medium** | 4.0-6.9 | Affects functionality or availability; limited impact on confidentiality or integrity | 2 weeks |
| **Low** | 0.1-3.9 | Minor issues with minimal security impact; often requires specific configurations | 30 days |

### What Constitutes a Security Vulnerability

<!-- Clear scope definition helps reporters understand what qualifies for security review -->
**Security vulnerabilities include:**
- Remote code execution or arbitrary command execution
- Privilege escalation
- Unauthorized access to files or data
- Cryptographic weaknesses
- Denial of service vulnerabilities
- Unsafe deserialization or unmarshalling
- Cross-site scripting (XSS) in web-based features
- Injection attacks (SQL, command, path, etc.)
- Authentication or authorization bypasses
- Unsafe handling of user input or file uploads
- Memory safety issues (buffer overflows, use-after-free, etc.)

**Not considered security vulnerabilities:**
- Feature requests or enhancement suggestions
- Bugs that require physical access to the machine
- Issues that require user interaction combined with social engineering
- Missing or incomplete documentation
- Performance issues (unless they constitute denial of service)
- Cosmetic UI issues
- Issues already known to the Blender team (please check [projects.blender.org](https://projects.blender.org) first)

### Response Timelines

**We commit to the following timelines:**

1. **Initial Assessment** (24 hours): We will review your report and confirm receipt
2. **Severity Determination** (48 hours): We will assess the vulnerability severity
3. **Development of Fix**: Timelines depend on severity:
   - **Critical**: Fix within 7-14 days of assessment
   - **High**: Fix within 30 days of assessment
   - **Medium**: Fix within 60 days of assessment
   - **Low**: Fix within 90 days of assessment
4. **Patch Release**: We will aim to release a patched version as soon as possible
5. **Public Disclosure Coordination**: We coordinate the timing of your disclosure with our release schedule (see Responsible Disclosure Timeline below)

### Responsible Disclosure Timeline

<!-- 90-day timeline balances rapid patching with developer capacity and user deployment cycles -->
We follow a 90-day responsible disclosure framework (with flexibility for critical issues):

| Phase | Duration | Description |
|-------|----------|-------------|
| **1. Private Reporting** | Day 0 | Vulnerability is reported to the security team |
| **2. Validation & Triage** | Days 1-5 | Security team confirms the issue and determines severity |
| **3. Development** | Days 6-35 (typical) | Development team works on a fix; varies by severity |
| **4. Testing & Review** | Days 36-55 (typical) | Security review, regression testing, quality assurance |
| **5. Staging** | Days 56-80 (typical) | Code review, integration with release candidate |
| **6. Public Release** | Day 80-90 | Patched version is released to the public |
| **7. Public Disclosure** | Day 90+ | Security advisory and fix details are disclosed publicly |

**Special Cases:**
- **Critical vulnerabilities** actively exploited in the wild may be expedited
- **Coordinated disclosure** requests are accommodated when possible
- If a fix requires significant architectural changes, timelines may be extended (with notification to the reporter)
- If you've independently discovered a patch, we'll consider integrating it to accelerate the timeline

---

## CVE Coordination

<!-- CVE assignment integrates with public vulnerability databases for transparency and tracking -->

### CVE Assignment

<!-- Only high and critical vulnerabilities receive CVE IDs to maintain database quality -->
For vulnerabilities determined to be of sufficient severity (High and Critical), we will request CVE identifiers from:
- [MITRE CVE](https://cve.mitre.org/)
- [NVD (National Vulnerability Database)](https://nvd.nist.gov/)

### CVE Timeline

- **CVE Assignment Request**: Made after we've confirmed the vulnerability and started development
- **CVE Publication**: Coordinated with our security advisory release
- **CVE Details**: Publicly disclosed after the patched version is released

### Security Advisory Format

When disclosing vulnerabilities publicly, we provide:
- Affected versions and components
- CVSS score and severity rating
- Description and impact
- Affected user base
- Remediation steps (upgrade to patched version)
- Acknowledgment of the reporting researcher (see below)
- CVE identifier (if assigned)

---

## Acknowledgment and Attribution

<!-- Recognition and attribution encourage responsible disclosure and community contribution -->

### Recognition of Security Researchers

We recognize and appreciate the work of security researchers who responsibly disclose vulnerabilities. When a vulnerability is publicly disclosed, we will:

1. **Credit the Reporter**: We acknowledge the security researcher in the security advisory by name/organization (unless they request anonymity)
2. **Project Recognition**: Top contributors may be recognized on our security acknowledgments page
3. **Press Release**: For critical vulnerabilities, the researcher may be acknowledged in press communications

### How to Request Acknowledgment

- **Default**: You will be credited with your submitted name/organization
- **Anonymous**: If you prefer anonymous disclosure, explicitly request this in your report
- **Pseudonym**: You may provide a preferred name or pseudonym for acknowledgment
- **No Credit**: You may decline acknowledgment entirely

### Disclaimer on Liability

<!-- Safe harbor protections are essential to encourage responsible disclosure without legal risk -->
By reporting a security vulnerability to Blender:
- You are acting in good faith to improve security
- You are not engaging in unauthorized access to systems or data
- You are not intentionally disrupting service availability
- Your report will be treated confidentially during the embargo period

<!-- Safe harbor clause protects legitimate security research and vulnerability testing -->
**Safe Harbor**: Blender will not pursue legal action against security researchers who:
- Conduct testing on systems they own or have explicit permission to test
- Follow this responsible disclosure policy
- Do not access, modify, or destroy data beyond what is necessary to demonstrate the vulnerability
- Do not disclose the vulnerability until the embargo period has ended or we've publicly released a fix

---

## Guidelines for Security Researchers

<!-- These guidelines ensure responsible disclosure practices that protect all stakeholders -->

### Do's ✓

<!-- Recommended practices for ethical security research and vulnerability disclosure -->
- **Do** report vulnerabilities through the official channels listed above
- **Do** provide detailed information to help us reproduce and fix the issue
- **Do** give us reasonable time to develop and release a fix before public disclosure
- **Do** respect the 90-day disclosure timeline unless we've explicitly coordinated otherwise
- **Do** test on non-production instances when possible
- **Do** keep communication professional and respectful
- **Do** contact us if you have questions about the reporting process

### Don'ts ✗

<!-- Practices to avoid to prevent harm to users and maintain trust in the disclosure process -->
- **Don't** publicly disclose vulnerabilities before we've released a fix
- **Don't** attempt to access systems or data you're not authorized to access
- **Don't** test on production systems without permission
- **Don't** demand payment or compensation for vulnerability reports (we appreciate your contribution to security)
- **Don't** disrupt service availability or cause denial of service while testing
- **Don't** modify, delete, or exfiltrate data to demonstrate impact
- **Don't** report vulnerabilities through public issue trackers, forums, or social media

---

## Out-of-Scope Vulnerabilities

<!-- Clear out-of-scope criteria help manage expectations and direct reporters appropriately -->
The following are typically out-of-scope and will not be eligible for acknowledgment or CVE assignment:

- **End-of-Life Versions**: Vulnerabilities in Blender versions that are no longer supported (typically the last 2 release series are actively supported)
- **Third-Party Dependencies**: Vulnerabilities in third-party libraries should be reported to the upstream project; however, if the vulnerability affects Blender's use of the library, it may be in scope
- **User Configuration Issues**: Security issues resulting from insecure user configuration or deployment
- **Feature Requests**: Requests to add security features or functionality
- **Python/Add-on Security**: Vulnerabilities in third-party add-ons or user scripts are out-of-scope; report these to the add-on author
- **Theoretical Vulnerabilities**: Issues without demonstrable impact or a clear attack vector

---

## Security Best Practices for Blender Users

<!-- Defensive measures users can take to minimize security risk -->

### Protecting Your Blender Installation

<!-- Proactive steps for maintaining a secure Blender installation -->
- **Keep Updated**: Always run the latest stable version of Blender
- **Download from Official Sources**: Download from [blender.org](https://www.blender.org/download/) only
- **Verify Integrity**: Check file checksums and signatures when available
- **Python Security**: Use the `WITH_PYTHON_SECURITY` build option to restrict Python script execution in blend files by default
- **Run with Least Privilege**: Don't run Blender with administrative or root privileges

### If You Use Blender with Untrusted Files

- **Sandbox Execution**: Consider running Blender in a sandboxed or isolated environment
- **Review Scripts**: Inspect Python scripts before executing them
- **Disable Auto-Execution**: Configure Blender to not automatically execute Python on file load

---

## Contact Information

<!-- Centralized contact reference for security-related communications -->

| Purpose | Contact |
|---------|---------|
| **Security Vulnerabilities** | security@blender.org |
| **General Security Questions** | security@blender.org |
| **Security Advisory Subscribe** | https://www.blender.org/subscribe/ |
| **Vulnerability Tracking** | https://projects.blender.org |
| **Public Issues & Features** | https://projects.blender.org |
| **Developer Communication** | https://devtalk.blender.org |

---

## Security Advisories

<!-- Public disclosure channels for security updates and vulnerability information -->
Security advisories are published on:
- [Blender Security Advisories](https://www.blender.org/security-advisories/)
- [NVD (CVE Details)](https://nvd.nist.gov/)
- [Mailing List](https://www.blender.org/subscribe/) (subscribe for notifications)

---

## Changelog

<!-- Version tracking and review schedule ensure policy stays current with security landscape -->

**Document Version**: 1.0  
**Last Updated**: 2024  
**Next Review**: 2025

This security policy is reviewed and updated annually to reflect changes in threat landscapes and Blender's security practices.

---

## License

<!-- Policy licensing and distribution terms -->
This security policy is provided under the same license as Blender (GNU General Public License, Version 3).

---

## FAQ

<!-- Common questions and clarifications for security researchers and users -->

**Q: Why can't I report vulnerabilities through GitHub/GitLab issues?**  
A: Public issue trackers create a risk of exposure before patches are available. We use private reporting channels to ensure responsible disclosure.

**Q: What if I find a vulnerability that's already public?**  
A: Even if a vulnerability is already known, please report it formally. We'll still investigate and coordinate a fix if needed.

**Q: Can I sell my vulnerability information?**  
A: While we don't offer bug bounties, we deeply appreciate your contribution to Blender's security. Many organizations do offer recognition and may provide speaking opportunities at conferences.

**Q: How do you determine if a bug is a vulnerability vs. a regular bug?**  
A: We examine the security implications: Does it affect confidentiality, integrity, or availability? Can it be exploited for unintended access or privilege escalation? Does it require user interaction or specific conditions? Our security team makes the final determination.

**Q: What happens if I disclose a vulnerability publicly before it's fixed?**  
A: We will still work to develop a fix quickly. However, this puts users at risk. We will ask for your cooperation in removing the disclosure and will be less likely to provide formal acknowledgment.

**Q: Are you accepting bug bounties?**  
A: Blender does not currently offer a bug bounty program. However, we provide formal acknowledgment and recognition of researchers who contribute to our security. Consider supporting Blender through [donations](https://www.blender.org/foundation/donate/).

---

**This policy demonstrates Blender's commitment to security and responsible vulnerability handling. We value the security research community's contributions to making Blender safer for millions of users worldwide.**
