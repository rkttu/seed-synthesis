# Microsoft Copilot Studio

**Tier 2** · Experimental package for an agent using the Microsoft Copilot harness

From the repository root, run `python scripts/package_microsoft.py ./seed-synthesis.zip` with Python 3.10+. In an eligible agent built with the **Microsoft Copilot** harness, choose **Build → Skills → Add skill → Upload a skill** and select the ZIP. Review the imported files, then use **Preview** to test a synthetic Greenfield or Hybrid request. Check tenant availability and usage-based billing before testing.

The package supplies instructions, references, and templates. Use the Markdown fallback when the agent has no project filesystem. In a tenant test, check that the agent reads its supporting files and records explicit approval in the review output before the user transfers a prompt to Spec Kit.

Microsoft's current English upload guide applies the Microsoft Copilot harness name to this path. The broader harness overview also documents skills for the GitHub Copilot harness. Confirm the available Build and Skills screens against the upload guide in your tenant. A dedicated GitHub Copilot harness adapter, a Standard harness Topic port, and a Customer Conversation harness port are roadmap targets.

- [Microsoft Copilot Studio skill upload and prerequisites](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/skills-add-existing)
- [Create and preview skills on the Microsoft Copilot harness](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-create)
- [Copilot Studio harness overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)
