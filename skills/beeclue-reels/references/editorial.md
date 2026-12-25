# Understand it in one viewing

## Before synthesis or rendering

The editor owns this assessment. Do it locally, including when using a native renderer or an external voice workflow. A review request alone never authorizes a new take. Keep the original and each revision separate. Use the requested scope and do not charge for rejected ideas.

1. Write the single sentence the intended viewer should remember. For education assume a curious beginner unless the brief specifies another audience. Pick one question the viewer already cares about. Put tangents in defer for future episodes.
2. Compare three hooks unless locked. Prefer a familiar action the audience can recognize muted. Test a literal demonstration against an analogy. Discard any metaphor that requires a second explanation or implies a false mechanism.
3. For education set educational to true in reel.json. Map familiar situation → curiosity → demonstration → connection → takeaway → engagement to 1-based scene numbers. Beats can share a scene. Show the familiar action, then match the technical action visually. Introduce a technical term after its meaning is clear. Keep the question and one action on screen immediately before branding. Make it answerable from this lesson.
4. Read aloud once. Cover the script and paraphrase the change in everyday words. Name the likeliest misunderstanding. Record the retell as an editorial prediction unless a real viewer supplied it. Never invent feedback. Cut distracting scenes, leave space for the reveal and score again.
5. Run the check below. If any check fails or the total is under 85, fix the actual script or shot plan and reassess. Never raise scores solely to proceed. Respect locked material. If a necessary change exceeds permission, explain that specific conflict. For a pitch or script only, stop at the requested stage.

## Six questions

For each key in checks, supply pass_check and concrete evidence from the script or visual plan. A failure outweighs the total.

- audience — Can this audience follow the story, including someone without technical training?
- one_lesson — Is the central idea expressible in one plain sentence?
- no_prerequisites — Are unfamiliar ideas demonstrated before the viewer needs them?
- every_scene — Would removing each scene lose a specific part of the explanation or payoff?
- simpler_visual — Is the analogy simpler than its subject, or does a direct demonstration remove the need for one?
- retell — Could the viewer explain the idea in their own words after one viewing?

## Editorial score

Assign integer points with one reason per category. Award full marks for specific evidence, partial marks for unresolved weaknesses and zero for a missing element. This is editorial judgment. It cannot establish reach, retention or audience comprehension.

| Key | Maximum | What earns the points |
|---|---:|---|
| clarity | 25 | The intended viewer can explain the core change unaided. |
| hook | 20 | The first frame gives a reason to stay and the promise is paid off. |
| story | 15 | Each action leads naturally to the next. |
| visuals | 15 | The demonstration reads on a phone with sound off. |
| entertainment | 10 | Surprise, delight or tension serves the lesson. |
| retention | 10 | Viewers get a reason to continue and time to absorb the answer. |
| action | 5 | One relevant question and one easy response. |

## Local workflow

Run from the skill folder with the actual script and scene plan, before creating media. A minimal review spec has slug and scenes with line and role when spoken. Use one spec per version. Set educational and tier explicitly during planning.

    python3 -B scripts/editorial.py init "$SPEC"
    python3 -B scripts/editorial.py check "$SPEC"

The editor fills editorial.json beside the spec. An empty draft never passes. Use --review PATH for a separate review file. Store the review in the customer project. The check validates recorded evidence, score bounds, completeness and the manifest fingerprint. It cannot read minds, assess truth or inspect a linked file. Recheck changed external artwork, scripts and factual claims manually. Regenerate the draft for a changed spec, carry forward only still-valid evidence and review the changes. A verified score never replaces voice consent, spend authorization, rights or release checks.

The compact pipeline, render.sh, local say and the voice helper enforce the check. For native production run the check before invoking third-party tools. After rendering, watch once muted and once with sound. If the answer changes, reopen the editorial decision. If a real viewer is available, ask “What did you learn?” before revealing the intended answer. Report unknown comprehension honestly.
