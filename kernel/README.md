<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# GeometricPhaseLabKernel

*Updated 30 November 2026*

`ff_gplabkernel.nb`: the kernel of the Geometric Phase Lab, one cell, made like `ff_hoshinokernel.nb` (ccn-hoshino-and-colleagues, `common/cloud-keys.md` and `common/wolfram-cloud-build-process.md`).

## Deploying (the owner)

**Account: `ccn`.** The Lab is a public page, so its kernel and both its keys live in `ccn` (`common/cloud-accounts.md`). The cell refuses to deploy unless its address resolves to `https://www.wolframcloud.com/obj/ccn/`.

1. `mode = ccn`. Once, signed in to `ccn`, in a new notebook closed without saving:
   ```
   CloudPut["<your own pass key, at least 20 characters>", "GeometricPhaseLab/passkey", Permissions -> "Private"]
   CloudPut["<the chat key from Anthropic>", "GeometricPhaseLab/apikey", Permissions -> "Private"]
   ```
   The chat key is needed only for Ask the TA; the Lab's cells run without it. Or point `passKeyObject` and `chatKeyObject` at the top of the cell to objects you already have.
2. Still in `ccn`: open `ff_gplabkernel.nb` fresh, evaluate it, quit, and sign back in to `ccn2`. The URL is `https://www.wolframcloud.com/obj/ccn/GeometricPhaseLabKernel`.
3. Check: `curl -s -X POST https://www.wolframcloud.com/obj/ccn/GeometricPhaseLabKernel -d mode=ping` answers which deployment is live, whether the language loaded, and whether both key objects were found (true or false only).
4. In the Lab, under Connect, type the pass key.

## Modes

| Mode | Key | Does |
|---|---|---|
| `ping` | none | the deployment, the language commit, `language_loaded`, `apikey_found`, `passkey_found` |
| `gp` (default) | pass key | one Lab cell with the paper's language loaded: its ✓/✗ lines, messages and result as `text_b64`, graphics as a PNG |
| `wolfram` | pass key | the same without the language |
| `chat` | pass key | for Ask the TA: a conversation passed to the chat service with the stored key, never returned |

A refused key gets the stored and sent lengths and an 8-character fingerprint of the key sent, never the stored key. Spaces and surrounding quotes in a key are dropped.

The language is read from GitHub geometric-phase at the commit named in the cell (`languageCommit`) when the cell is evaluated; after the language changes, that commit is updated here and the cell evaluated again.

## Releases
- **05:43, 30 November 2026:** the language at commit `adf0f50`, which prints the Lab's symbols in their own notation through `Print` as well (the TA's `Print` lines had shown the inner form). Released by the owner at 05:58; `ping` (05:59) names this deployment and commit, with the language loaded and both keys found.
- **04:08, 30 November 2026:** the first release, the language at commit `32c1f80`.

## Live (30 November 2026, 04:08)
Deployed by the owner in `ccn`. Checked as a stranger (a plain `URLRead`, no login): `ping` answers `language_loaded`, `apikey_found` and `passkey_found` all true; a wrong key is refused with the lengths and a fingerprint only. The Lab's settings now name this kernel.

## Tested (30 November 2026), with every cloud function blocked
`ping`; a Lab cell with its check (✓, and the curvature (0, 1, 0) in 𝔰𝔢(2) on ⅆp1∧ⅆp2); a wrong key (lengths and fingerprint); a key with spaces; `chat` without a chat key (503); graphics as PNG. The account guard: in `ccn2` the cell refuses and nothing is written; in `ccn` it deploys. The notebook was saved by the front end and read back: one Input cell, `SyntaxQ` true, 11 `(*` and 11 `*)`.

© Computational Classnotes · CC BY-NC-SA 4.0
