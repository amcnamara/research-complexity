# What happens if the bit is guessed at random?

**Accuracy control.** This changes the error model of [the exact theorem](bit.md). Consider an almost surely halting machine with fresh independent fair bits, finite local transitions and no clock. It has the same input convention and still returns one answer. Average success $`p`$ over independent uniform $`x,y,b`$ and the machine coins. The motion $`M`$ on the sampled execution excludes the header and includes everything through halt. For $`d,L,W,c`$ as in the exact proof, put $`T=W(c+1)`$. Then for every sufficiently large even $`m`$,

```math
p\le \frac34+\frac12\mathbb E\min(1,M/T)+2^{-\Omega(m/d)}. \qquad (5)
```

Thus if $`p\ge 3/4+\eta`$ for fixed $`\eta\gt0`$, then $`\Pr[M\ge\eta T]\ge\eta-o(1)`$. In particular expected motion is $`\Omega_{M,\eta}(m^2/(dL))`$ when the machine has this advantage. This includes worst-case success above the threshold. The converse at exactly $`3/4`$ is linear total time **on every branch** and succeeds on each well-formed word with that probability. Guess the layout with one fair bit. Upon verifying the format, use the computed answer on agreement with the true selector, and an independent fair answer on disagreement. Reject malformed words exactly. Thus the usual allowance of error $`1/3`$ already erases this separation.

## Coupling that respects visits

Fix one tile offset. Use an extra visit boundary immediately after $`x`$ on **every** execution. At that boundary log the additional fields in the concentrated case of [the record](bit.md#one-extra-snapshot-only-on-a-concentrated-first-word), including the snapshot only if there is a concentrated tile. This adds at most a polynomial factor to the count for the light case. It preserves the same labeling and switch counts. The rule for cutting visits is now determined on arrival at an event.

Supply a separate infinite sequence of fresh independent draws to each visit number, consumed in local step order. Use another independent sequence for preparation on the header. This is the [visit coupling](../tape-reuse-late/coins.md) at `66feaea06711f989cff0f27d391d348948f075df`. On any given input the next address of a draw is determined before reading it and has not been used. Hence each execution has exactly its original law for this offset. No visit number is made visible to the control. Fix the sequences jointly over all inputs at this size. Almost surely every input in the finite test halts. The same data induce identical histories through the advance past $`y`$ for both selectors.

For fixed selector and fixed record, the **entire** record class is a product over its labels. Pasting visits uses the same draw sequence with the same local step indices even if previous visits changed duration. The prescribed events and counts therefore recur, the same tile is concentrated or none is, and the snapshot if present is reproduced. Thus every combination of projections is in the class. Using a single chronological array across inputs could shift the coins consumed by a later visit. A further cap on total steps or moves within a class could also spoil this product. We impose neither.

## Signed contributions

On a record with $`F`$ separated matching pairs choose a cut of labels separating $`t\ge F/2`$ pairs as before. The target sign is the sign of a dot product on these $`t`$ pairs, multiplied by one internal sign on each side. Average the rectangle indicators times the respective internal signs over the other bits on each side. The resulting functions $`a,b'`$ have values in $`[-1,1]`$. The answer is constant on the record. The absolute contribution of this class to the **unconditional** correlation of the answer with the target at the fixed selector is at most

```math
2^{-2t}|a^\top H b'|\le 2^{-t/2},\qquad H_{uv}=(-1)^{u\cdot v}.
```

Indeed $`HH^\top=2^t I`$ by the sign cancellation in the exact proof, and each Euclidean norm is at most $`2^{t/2}`$. This uses the full rectangle property even for incorrect answers.

Call a class expensive if more than $`c`$ crossings occur. Among the other classes, the concentrated ones have $`F\ge m/2`$ after splitting, and the light ones with $`F_b\ge m/(16d)`$ need $`t\ge m/(32d)`$. By (3) of the exact proof, these two collections together contribute at most

```math
(2c+2)3qW U\left(2^{gW-m/8}+2^{-m/(64d)}\right)
=2^{-\Omega(m/d)}
```

in absolute correlation, where $`U`$ is the record count. For each fixed data pair at most **one** selector can belong to any remaining cheap class. Otherwise (2) is violated on the common data labels since $`R\le c`$. These remaining classes contribute at most $`1/2`$ when averaging the two selectors. The expensive classes contribute at most their probability.

Average over the arrays, then over offsets. For each offset first return to the original law of the machine. On a single execution at most $`\min(W,M/(c+1))`$ offsets can have more than $`c`$ crossings, by summing the crossing counts. It follows that

```math
2p-1\le \tfrac12+2^{-\Omega(m/d)}+\mathbb E\min(1,M/T).
```

This is (5). To obtain the probability assertion use $`\mathbb E\min(1,M/T)\le\eta+\Pr[M\ge\eta T]`$. The proof concerns only the control language. It gives no randomized circuit-table bound.
