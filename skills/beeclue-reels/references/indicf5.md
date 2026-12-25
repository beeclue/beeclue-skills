# Optional Hindi narration with IndicF5

Run `python scripts/voices.py list --engine indicf5` in the intended dedicated environment. This checks basic prerequisites only. Missing components mean setup required. Always offer eligible alternatives. Never substitute a voice or use another provider's output as a reference by default.

The [AI4Bharat model card](https://huggingface.co/ai4bharat/IndicF5) describes access conditions, dependencies, reference inputs and sample format. Have the user accept gated access themselves. Use a complete pinned local snapshot with its dependencies in an isolated environment, set INDICF5_MODEL to its absolute directory and review model code before use. The loader executes snapshot Python. Use a sandbox with no outbound connectivity or secrets. Offline loader flags alone cannot constrain custom code.

Ask whose voice, which authorized recording and exact transcript to use for each role. Confirm permission for synthesized speech and the intended distribution, license, model code review and per-title approval separately. Keep the reference files and transcript private outside the skill. No built-in narrator is selected. Follow [language defaults](language.md). If Roman Hindi is unsuitable, ask before using Devanagari even for synthesis. Check transcript accuracy by listening.

Use the standalone workflow. Review reel.json with speech set to indicf5 and complete editorial review. Use a local alias, never a file path as the alias. Only after the confirmations above run the following in the isolated environment.

```sh
python scripts/voice_gate.py --mode local --role "$ROLE" --voice "$ROLE=$ALIAS" --approve-local-once &&
python scripts/voices.py take --engine indicf5 --spec "$SPEC" --reel "$SLUG" --role "$ROLE" --voice "$ALIAS" --text "$LINE" --reference-wav "$REF" --reference-transcript "$TRANSCRIPT" --speaker-consent --model-code-reviewed --approve-local-once --license-reviewed --out "$OUT"
```

Inspect pronunciation, speaker consistency and pauses before proceeding. Align captions to actual takes. For compact rendering use a separate reviewed recording-mode manifest with the finished WAVs. Never send a reference to the cloud. No automatic downloads, fallback or reused approvals.
