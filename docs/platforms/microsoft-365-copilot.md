# Microsoft 365 Copilot

**Tier 2** · Experimental package for two documented upload surfaces

Generate the ZIP from the repository root with Python 3.10+.

```text
python scripts/package_microsoft.py ./seed-synthesis.zip
```

The ZIP puts `SKILL.md` at the archive root and includes its reference and template files. Upload the whole ZIP so the skill can read its supporting files. If file writes are unavailable, ask the skill for labeled Markdown sections to review, then move the approved feature prompt into an initialized Spec Kit project separately.

## Personal skill in Copilot Chat

Microsoft documents this surface as generally available for eligible Microsoft Copilot Premium users. Microsoft Purview Information Barriers are among the restrictions to check for the tenant. Open **Agents → More agents**, use the menu next to **Add**, and choose **Upload skill**. Select the ZIP, then select the installed skill in chat and try a synthetic prompt.

## Declarative agent in Agent Builder

Use an eligible subscription and check tenant settings. In the declarative agent, open **Configure → Skills → Add** and upload the ZIP. Test it from **Try it** with the sample prompts. Agent Builder limits apply to this route separately.

## Verification and roadmap

The repository verifies ZIP layout offline. Tenant upload, resource retrieval, invocation, and approval behavior are acceptance tests for first-party support here. Test both surfaces independently using the [evals](../../skills/seed-synthesis/evals/README.md). Plugin manifests and tenant-wide distribution are future work.

- [Microsoft Copilot Chat skills and requirements](https://learn.microsoft.com/plugins/build-copilot-chat-skills)
- [Agent Builder skill uploads](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills)
