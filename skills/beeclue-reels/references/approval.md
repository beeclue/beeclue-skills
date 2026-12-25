# One image before production

For every new Reel and visual revision, select the renderer before creating any new artwork or preview. Use [renderer selection](renderers.md) to compare available options against the confirmed brief. Record the chosen engine, why it suits the hook and proof, and why the best alternative lost. Respect an explicit engine request. If unavailable ask before substituting. For native projects record the actual source engine even when FFmpeg assembles the output.

## Preview only

After intake, writing and editorial review, make only lightweight storyboard stills or snapshots. Do not draw finished assets, synthesize speech, purchase assets or render the full timeline yet. Use existing authorized assets, low-cost shapes or clearly marked stand-ins. Show planned titles, sample subtitle placement, aspect ratio and actual visual direction. Label mockups accurately. Prefer ten distinct story moments over uniform sampling. Include the opening, action, transition, evidence, payoff, viewer question and ending. Reserve frame 10 for a planned outro, otherwise use the last story beat. For short stories vary the action within shots. Never pad with repeated stills.

Deliver exactly **one image per Reel**, with **ten** ordered frames in two rows of five, numbered 01–10. A separate bottom band must read exactly:

Built with beeclue-reels (github.com/beeclue/beeclue-skills)

The footer belongs only to the decision image. Never add it to the cover, final video or customer outro. Inspect the actual sheet for safe text, bad crops, blank frames, duplicates and chronology. Fix failed samples before showing it. Embed it in the conversation, identify the renderer and ask “Do you approve this ten-frame preview for production, or which frame numbers should change?” Stop until the user explicitly approves this version. A request to make a Reel, a previous approval or silence does not count. Record the answer and sheet identity locally. Rebuild and ask again after a visual, timing, renderer or brief change. Approval covers production only.

## Implementation

For [compact builds](compact.md), show board.png and retain board.json. Only the operator can attest actual user approval. The CLI verifies the file match, not human consent. Use preview_times for precise sampling. For other engines export ten stills in the chosen tool's draft mode or create ten low-detail storyboard panels before drawing final art. Assemble them in chronological order with Pillow:

    python3 -B scripts/board.py /project/v1/board.png /project/v1/frame-{01..10}.png

Keep a versioned project decision record with project, brief, engine, board path and user response. For native production check that record before rendering. Check the renderer choice again before full production. If the final footage is later imported into compact, approve the matching imported preview before encoding. The final QC sheet serves a different purpose and cannot substitute for this step. A script-only job stops at the script. Review or posting of an unchanged export does not start a new production.
