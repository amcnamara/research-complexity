# Transfer evidence and checks

Start with [the length and threshold consequences](scale.md). The two inputs to that comparison are [a cut with an independently variable tail](cut.md) and [a movement lower bound](travel.md). The proposed additions are the common witness, variable-output cut accounting and a strong enough probability bound to charge physical transfer on a fixed late suffix. **Candidate, no independent review.** The one-tape decision time scale itself is prior work.

## Attribution and differences

* Hongmin Li, [ordered width v3, 8 November 2026](https://rstation.ai/problems/computer_science/papers/2/v3), [downloaded text](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download), Git blob `095628eacee74c17b9f4a443adb432dcab1a970e`. Proposition 1, §4 and (9) give the counting and identity baseline, including arbitrary permutations. Our proof takes increasing binary order only, packs directly, and forbids a cross if **any** last quarter could work. It needs to reserve a circuit budget for that last quarter. The ordinary identity by itself gives no hard continuation and no upper bound on reuse.
* Li's other paper on [one-tape threshold transfer v3, 9 November](https://rstation.ai/problems/p_vs_np/papers/2/v3) and [v4, 25 November](https://rstation.ai/api/v1/papers/p_vs_np_2/versions/4/download), blobs `4dfb8194da967fb851f71bee7f07f0a5f760eb23` and `ce9f8bcbed3a9133f904a98669f4304181c4fe7d`, §§3.1–3.3. In both versions the model has pauses, bounded append per step and global exactness. Theorem 3.1 uses a separate comparison with each word in the actual YES image. In our notation its bound at polynomial time and length has $`\sqrt{\max(T,N)}\log(M+T+N+2)+\log(K+1)\ge S/\mathrm{polylog}(N)`$ up to constants. Corollary 3.3 already forces exponent at least $`2\mu`$ for fixed $`0\lt\nu\le1/2`$. The statement at $`\nu=1/2`$ in [our (9)](scale.md) recovers that exponent. When $`s=o(S)`$ at polynomial length the candidate here forces $`\Omega(NS)`$ moves after a common prefix, including the region between exponents $`2\mu`$ and $`1+\mu`$. No lower bound on information conditioned on NO words is claimed.
* The [STACS Theorem 16 and Remark 19 comparison](scale.md) uses the [published conference paper](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11), blob `a72a88681565272e6f4e7910b7f0e5945aa62b3c`. The oracle result and Li's derivation are comparison points. The movement proof uses neither theorem as a premise.
* [Khanukov v1.0.1](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex), blob `344b1afca9f7deb42488990ad34f6f091402b4ce`, gives the task, shared-symbol and row arguments and a machine-independent source. Compare [v1.0.2 §10](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L274-L303), blob `6ef648a7597526e371b13fb6f9992fd03b0f7321`. [Thistlethwaite's v1 source](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex), blob `0faa1f386ba3042215ed6a8fefe8c2e1b350745c`, already uses simultaneous products and field-polynomial circuits to reach the $`NS`$ scale. The stronger source here uses [the asymptotic rank input](https://arxiv.org/pdf/1906.07456v2#page=31) for sufficiently large power-of-two degrees only. The elementary alternative uses Khanukov's source at arity $`n-2`$. I checked the paper arguments used here, without rebuilding their formalizations.
* Relative to those splicing arguments, the records here concatenate visits of multiple whole pieces, taking one large slack per group even when the path disperses consumption over many slabs. They use the order within a packet and endpoint symbols, without prescribing identical visit durations. Splicing may exceed the original deadline. This is why we retain soundness on every hybrid at **all** times. The per-word probability bound survives a union over $`2^{c S\log S}`$ outputs with a sufficiently small fixed $`c\gt0`$.
* Local anchors are the [SCALE simulation](../tape-scale/simulation.md) at `70ce45d308271e8df691a2b348e722b7b9a6ea70`, [degree test](../tape-scale/comparison.md) at `174382ba87511dcbbcfd02eee3099dca327f1ef5`, [REUSE control](../tape-reuse/alternation.md) at `3c54e4443c54b5f8cbe271c4323a2baa292e20eb`, [WINDOW comparison](../tape-window/comparison.md) and [bound](../tape-window/ceiling.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e`, and [SOURCE path accounting](../tape-source/paths.md) at `72b674b10e1ac0c5ffe1a394c9e1e7a687de6f07`. The latter distinguishes soundness by a deadline from all-time soundness and varying probability slack from changing budgets. The present claim does not import that clock conversion.

I searched the shared program and historical indexes for threshold transfer, materializers and adaptive splicing, the academic title index for one-tape threshold transfer and the web for the same operations. Local historical vectors were stale and the academic title search missed even a known item. I followed the program bibliography to the versioned texts. Priority remains open.

## What was verified

[Cut.lean](Cut.lean) proves `combine` for arbitrary emission lengths, `width` for a finite identity with a replay premise, and `joint` for events with a per-row per-output count bound and row uniqueness given the output and record. [Packets.lean](Packets.lean) proves `exists_poor`, `local_mass`, `one_word` and `outputs`. This covers the finite counting step from the product, total fee, Kraft and marginal assumptions through the probability bound. In `one_word` use the full seed count for `m`, take `depth` to be the maximum realized code length and round the upper bound on the integral total fee **down**. The local record includes slab and piece numbers, so distinct packets on one path are distinct even when they consume nothing.

The Lean checks used version 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The axiom reports list `propext` and `Quot.sound` for `combine` and additionally `Classical.choice` for each other theorem. The source law, circuit size, identity construction, tape replay, record encoding, capacity estimates and asymptotic substitutions remain paper arguments.

[Finite replay](replay.py) uses three small unrolled local controls, two emission policies and optional input-dependent detours on a prefilled tape. Each control has a fixed finite program counter and can read, overwrite, stay, move or pause. It exhausts all $`6{,}144`$ input and control pairs, groups by one output and the exact local fields, and checks each hybrid by running the machine anew and matching every transition. It uses one realizing donor per distinct local tuple and one reference per ordered tuple of packet records. There were $`5{,}600`$ such references and $`6{,}272`$ replays, including $`672`$ duration changes, $`64`$ reference products with multiple varying packets and $`216`$ selections from a donor with a different packet count. The cut control also checked $`12{,}992`$ possible prefix exchanges at lengths one through five. These are model controls, with no circuit minimization and no claim to exhaust arbitrary machines.

From the checkout root run

```sh
dir=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-stream
python3 -B "$dir/replay.py"
(
  root="$PWD/$dir"
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Cut Packets
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "$root/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$dir/cut.md" "$dir/travel.md" "$dir/scale.md" "$dir/audit.md"
node --test graph/test_markdown_math.cjs
```
