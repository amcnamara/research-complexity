# Direct checks of the split masks and a correction to the earlier panel

## A right cut sign in the earlier finite example

In [the earlier script](../ge-unary-real/count.py) at `fbc855ab75ebca642c8c15cd997e08b90a68e724` the eight-coordinate panel identifies the pattern $(1,0,0)$ on the first terminal activity, first left suffix and first right suffix as a mismatch. That description in the script and [verification paragraph](../ge-unary-real/count.md#verification) is incorrect. At this first pair the two steps are $(X,L)$ and $(1,R)$. Both descend on $(X,L,R)=(1,0,0)$. A **left-only** descent requires $(1,0,1)$.

[panel.py](panel.py) recomputes the same eight coordinates from inclusion moments, tests all $`3^8`$ masks with the old cutoff $n$ and charges the extra $`2^{-k}`$ for the full parity pattern on $k$ coordinates. The peaks over all refinements of each specified event are as follows.

| $n$ | Both descend, reproducing the earlier output | Only left descends, corrected | Only left descends, bare |
| --- | --- | --- | --- |
| 2 | $`\frac{9}{512}`$ | $`\frac{11}{512}`$ | $`\frac{11}{512}`$ |
| 3 | $`\frac{1}{48}`$ | $`\frac{53}{12288}`$ | $`\frac{1}{384}`$ |
| 4 | $`\frac{1}{64}`$ | $`\frac{1}{1024}`$ | $`\frac{1}{1024}`$ |

At $`n\ge3`$ the three-bit event is inside the low range. Its bare value after the lift is $`2^{-n}/(16n)`$, agreeing with [the first-slot calculation](../ge-unary-real/ceiling.md) at `faed619375a5f1d619484bdcb7b5773a889d0106`. The $n=2$ event already sees the completion. The error concerns the interpretation of a finite check. Neither the analytical marked-port estimate nor the present application uses these numbers as a premise. The parent files remain pinned.

## Joint checks with actual auxiliary bits

[masks.py](masks.py) uses the split and regular formula constructors at `d4337517778b933262517898188bfa71777b55a6` and the injection calculation at `fbc855ab75ebca642c8c15cd997e08b90a68e724`. For all widths one through four it checks every raw polarity, lifted word, raw assignment, share choice and scan direction, totaling 139,808 conditional assignments. It verifies source implication and the conditional one-quarter bound for both values of every output coordinate. It checks the projection from the regular constructors on the selected raw clauses, including their other lifted words and the extra enforcers.

The next checks compare a full local law with the zero completion of its **output** sign moments through five. This is a deliberately small diagnostic cutoff. It does not instantiate the asymptotic parameters.

* The count panel uses the second terminal left port at its first slot and the first right port at its second slot for $n=8$. Its selected mismatch is $(1,0,1,1)$ in the order of the two steps. The common edge has weight $1/(2n)$ and the active unmatched left port has weight $`2^{-n}/(2n)`$. The other left-mate choices for this right port are exchangeable, so an earlier mate takes a fraction $1/(2n-1)$ when the common edge is absent. The right-unmatched contribution vanishes by the incidence identity against these local observations.
* The optional panel uses the first left suffix, first right activity and first right suffix for $n=4$. The pattern $(0,0,0)$ gives a left-only descent. Its weight is zero under the injection law.
* The pyramid panel uses the two children and the root in that order, with implication violation $(1,1,0)$. It uses the undiluted open-path law, with three nonzero cells of weights $-1,1,1$.

Each panel selects two lifted words differing on their last pair. The count panel takes both words' five switch bits together with the first share pair. The other two panels take all six shares and both sets of three switches. The cross-block panel takes the first pair, the first switch of the first word and the last switch of the second word from each block. A single Walsh cutoff is used across all twelve positions in this last test.

The check sums the original and completed tables over **every** ternary mask on each panel, verifying equality through width five. The legal counts below use sources from the two selected words per component. A changed mask has different signed values before and after the cutoff.

| Panel | Masks | Legal | Changed legal | Peak through five | Peak above five |
| --- | --- | --- | --- | --- | --- |
| Count | 531441 | 32805 | 32496 | $`\frac{7}{491520}`$ | $`\frac{6643669}{251658240}`$ |
| Optional | 531441 | 134980 | 129285 | 0 | $`\frac{39}{1024}`$ |
| Pyramid | 531441 | 134980 | 124786 | 0 | $`\frac{29}{512}`$ |
| Mixed | 531441 | 56889 | 54189 | $`\frac{7}{491520}`$ | $`\frac{1593559}{251658240}`$ |

The high entries show why low-degree annihilation alone does not imply that high-degree violations vanish. The [sign average](window.md) only needs exponential decay at a growing cutoff. The [adverse enforcer test](window.md#where-a-late-cutoff-fails-on-the-actual-formula) specifically demonstrates a failure of that decay when the order of operations is reversed.

## Replay

Run in this ticket directory with sibling files at the pinned versions. The second script also tests the absolute retention marginal estimate through $n=160$.

```sh
python3 -B masks.py
python3 -B panel.py
```
