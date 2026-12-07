# SpecAlign architecture

1. `open_case` freezes the https source(s) and the claim/fact with an empty verdict.
2. `adjudicate` has each validator `web.render` the page(s), `exec_prompt` a JSON verdict, and `gl.eq_principle.prompt_comparative` require an identical verdict label.
3. The contract stores only the agreed SETTLED verdict, quotes, and rationale.

This avoids deterministic-matrix designs that previously failed Builder Projects review.
