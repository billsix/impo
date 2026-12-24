# The exercise cache for Healthcare Foundations

**Status:** done 2026-12-24

**Created:** 2026-12-11 (agent, found during the December pin sync,
`tasks/archive/impo/2026/12/11/openstax-sync-upstream-pins-2026-12.md`)

`healthcare-foundations`, the fourth book in `osbooks-prealgebra-bundle`, embeds 190
OpenStax practice exercises. The maintainer ran `make fetch-exercises` on 2026-12-12,
which put them in the gitignored `checkout/`; on 2026-12-24 the agent copied them, with
their 5 images and the `COPYRIGHT` notice, to the folder's committed `exercises/`. All
190 that the book refers to are there.

**Found while preparing the first release:** a build in this tree had been using the
uncommitted cache, so the book looked complete here and would have come out of a fresh
clone, such as GitHub's, without its exercises. No other folder had an exercise in
`checkout/` that is not committed. `tasks/openstax-checkout-hides-fresh-clone-gaps.md`
proposes a check.
