# Verification boundary and reproduction

**WINDOW · circuit · author checks.** Run from the repository root with Python 3, the checkout's Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-local-renewal
for f in "$d"/*.py; do python3 -B "$f"; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for f in "../$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Three finite controls

[windows.py](windows.py) ranges over $`s\in\{2,3,4,7,8,13,16,31\}`$, $`S=s^2`$, displacement bounds $`8s,8S`$, rank phases and remainders including one. It checked 1,019,904 group survivals in both possible predecessors, 19,824 fresh groups with full support containment, 1,113 strips spanning two groups and 160 wraps. At each scale it also finds three failures.

* A systematic last symbol of the last new global group can depend on the position $`s-1`$ beyond the nominal end. Two possible rank-one generators agree on the truncated values but differ there. This only defeats determining that symbol from the truncated values alone. In a fixed instance other information, including long symbols, may determine it.
* If group addresses are relative to an unrecovered starting rank, two starts one rank apart have different first groups at a merge. Keeping the same relative slot without a shift fails. The residues of absolute groups distinguish these meanings.
* Copying the untranslated name across a swap of adjacent coordinates fails the sender equation. The corrected name passes.

[replay.py](replay.py) tests the entire small scan on all 210 masks of weights three and four among nine permissions. It uses two centers related by a shear in each triple, six finer changes in each center, and $`s=2`$, $`S=4`$ with short and combined radii three and five. Each local code repeats the three nonzero two-bit linear forms twice. Require five matches out of six. One arbitrary sender per center supplies both values. Reliable senders can lose a false slot before renewal. For the separate small coarse exchange each version holds two bits per long group of four. Query the other center at its translated name and use three positions per requested bit, requiring two matches. This finite exchange only tests the interface.

The scan has explicit count and rank pairs, exact injective keys on the observed fibers, sets of complete rows as flags and direct positive pair sums. The reference spans in the driver serve to check the invariant and select adverse deletions. In particular the request implementation never reads a reference solution. There were 59,166 table checks and 1,335,243 distributed reattachments. The first and second blocks inside a full coarse block began 420 times each. A last singleton block began 210 times. The driver deleted 924 false slots. There were 159,896 absent replies, 122,153 local row losses, 123,008 losses before cross-center requests and 46,669 during them, plus 1,186 failed admissions. Of 708 admitted merges from two distinct singleton starting-rank sets, 483 occurred on local boundaries. The decisions agreed at every reliable version on 171 positive and 39 negative masks.

[dictionary.py](dictionary.py) tests the [additional labels](keys.md) separately. The true fiber is one parity of a four-bit pair, with the high bit auxiliary. Two new maps are injective there, a third is constant, and one old map asserts all flags. One good old bank ranges over all subsets and another over the whole fiber and all single omissions. There were 13,824 projected tables and 18,432 requests, including 1,024 silent answers. On each of eight target vectors, removing the auxiliary term from the first map or ORing old maps before voting permits a wrong answer. The test also distributes concatenated keys as two-bit groups, with every unreliable position and every additional erasure set. It checked 15,360 groups and had 2,496 incomplete arrays. Each surviving array was correct. These controls diagnose missing information and order of operations. They do not establish an asymptotic lower bound or supply random tails.

## Seventeen local Lean lemmas

* [Slots.lean](Slots.lean) proves inclusion across arbitrary rank histories, reconciliation at a merge, uniqueness in a ring period, two-group coverage, fresh overhang and pullback through one displaced map. `withinPeriod` and `slotUnique` use `propext` and `Quot.sound`. The other five, `shrink`, `reconcile`, `requested`, `fresh` and `pullBack`, also use `Classical.choice`.
* [Center.lean](Center.lean) proves the cross-center patch from displacement and inverse hypotheses, and pointwise lookup and reattachment from inclusion and injectivity. `prefix_agrees`, `center_window` and `early` use `propext` and `Quot.sound`. `sender` also uses `Classical.choice`. `safe` and `attach` use no axioms.
* [Keys.lean](Keys.lean) checks projection from a complete observation, reindexing under an old majority, and the known member lookup under a separate new majority, including an activation gate. The majority argument follows [the earlier intersection proof](https://github.com/amcnamara/research-complexity/blob/01074531ff909ccfad8bd0d44a22692da372d39e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-queries/Channel.lean). `project` uses no axioms. `protects`, `reindex` and `lookup` use `propext`, `Classical.choice` and `Quot.sound`.

These are the results of `#print axioms` with the checks above. The gates, schedule induction, probability, expander decoder and full transfers rely on the mathematical arguments and cited inputs. The formal files do not build the full circuit. None of the small controls realizes the large matrix promise, implements every packed signal or verifies the long service at the proposed price. No independent review is claimed.
