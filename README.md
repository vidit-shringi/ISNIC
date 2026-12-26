# ISNIC · InternShield

A pilot for requesting a free project subdomain such as `my-lab.projects.internshield.in`. You supply hosting and HTTPS. Requests are public and require manual review. No domain is issued automatically.

## Request a name

1. Sign in to GitHub. Fork this repository and create one file under `domains/` named after your requested label, such as `domains/my-lab.json`. Alternatively, use the [request form](https://internshield-isnic.pages.dev/).
2. Replace both example values below. Use your lowercase GitHub login and a live site you control. Open a pull request against `main` with the new file only. Include a brief description of the project.
3. After preliminary review, a maintainer will ask you to configure the full custom hostname in your hosting account. Publish the requested one-time verification text at the original site to prove control. Never share passwords or tokens.
4. The maintainer will check name availability, DNS and HTTPS and report the result on the pull request. A merged request alone does not establish a working domain.

```json
{
  "owner": "your-username",
  "target": "my-lab.pages.dev"
}
```

The pilot accepts public, noncommercial software projects on Cloudflare Pages, GitHub Pages, Vercel and Netlify. Use up to 40 lowercase letters, digits and internal hyphens. No impersonation, credential collection, deceptive content or speculative reservations. Report abuse through Issues without sharing private information.

## Maintainer checklist

- Run `python -m unittest` and `python validate.py` from the repository root. The format checks do not prove ownership. Review any workflow edits separately.
- Match the author to the owner. Verify the unique challenge on the original host, the custom domain binding, and the absence of conflicting records or active requests. Reject expired, unrelated or misleading hostnames.
- Before allowing outside parties to host content, audit all InternShield services for parent-domain cookies, wildcard CORS and sibling-domain trust. Require host-only session cookies and explicit origin checks. Use a separate registered domain if isolation cannot be guaranteed.
- Only after review, add a DNS-only CNAME for the approved label under projects.internshield.in in Cloudflare. Never issue a wildcard. Check HTTPS and content before announcing activation. Remove a DNS record before releasing its hosting association to prevent a dangling CNAME. Recheck ownership periodically.
- This repository contains no production DNS credentials. Hosting deployments are separate from merges. Serve the form locally with `python -m http.server 8000 --bind 127.0.0.1 --directory site`.

## Local .internshield demonstration

The experimental resolver runs only on the loopback interface. It answers IPv4 queries for lab.internshield and demo.internshield with 127.0.0.1. It does not install system settings, forward queries or register a global TLD.

Install the dependency in a Python virtual environment and start the demo.

```sh
python -m pip install -r sandbox/requirements.txt
python sandbox/local_dns.py
```

In a second terminal, query the demonstration server.

```sh
nslookup -port=53535 lab.internshield 127.0.0.1
```

Stop the server with Ctrl+C. Public Internet users need a name under a registered domain.
