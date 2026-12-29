# The common braid gives longitude one

Use $W=W_0\rho$, $\beta$ and $s$ of [the braid lemma](braid.md). In one row suppress the index, let $N\equiv j\pmod r$ and put

```math
L_{2N}=\mathrm{plat}\big(W^{-1}\sigma_2^{2N}W\beta\big).
```

Use adjacent caps and orient down at port one. The braid is pure except for $\beta$. Starting at one, the plat visits the strands in order $1,n,n-1,\ldots,2$, alternating down and up. In particular it is a knot. Its top colors $u=v\cdot W$ close by (1) of the lemma since $h^N=h^j$. Its based meridian is $M=x^{-1}$.

**Claim.** In this exterior action the preferred longitude is one. We track actual paths even for operations returning a label. This lets us omit all the fixed reversed mirrors of the [earlier construction](../short-witness/proof.md#paying-for-the-fixed-mirror).

## Accounting for full twists

Temporarily normalize the paths just in the slot and in the explicit even powers of step 2 of [the row correction](braid.md#correcting-one-row-at-a-time), including their inverses inside $W^{-1}$. For a signed $2t$-crossing power on a pair of product $H$, a strand entering with geometric label $a$ has raw downward path $a^{-t}H^t$ by [the two-strand formula](../framed-period/period.md#the-two-physical-strands). Use $H^t$ instead on both strands. It conjugates the labels exactly as before.

In the oriented tour this removes a factor $M^{-t}$ per passage after transport to the front. Indeed in downward travel the discarded factor is $a^{-t}$ at entry. In upward travel the path is $H^{-t}a^t$ and the discarded factor is $a^t$ at exit, where the ordinary meridian is $a^{-1}$. For any prefix path $D$ the ordinary meridian there is $D^{-1}MD$, so in either case the factor moves across $D$ to the front. This works independently at every passage. The powers in $W$ and $W^{-1}$ cancel in this accounting, leaving $M^{-2N}$ for the whole tour. Normalized paths on an inverse word undo the forward paths since pair product is preserved.

## Comparing paths before rotation

First consider the pure braid

```math
F=W_0^{-1}\sigma_2^{2N}W_0.
```

It goes from the first projection after $W_0$ to the second projection after $W_0$. For each port its normalized downward path is the inverse of its path in the first run of $W_0$, followed by the slot path, followed by its path in the second run of $W_0$. We claim these resulting paths are **equal within each original adjacent pair**.

* Preparing the fresh pairs contributes the same path to both strands of each such pair, with trivial paths elsewhere, in each run. Every subsequent use as individual controls leaves those paths unchanged. Every use as two-port blocks adds trivial paths too, by the commutator calculation in the braid lemma. The three local crossings and their inverses then cancel on paths. The initial suffix pair is never used.
* Moving the inserted pair over the two preceding ports and returning it gives no paths at either step. Its product is one each time. The slot contributes $h^N$ on both the original second and third strands, now called $B,C$ during the correction. In the first run every row correction leaves $B,C$ with normalized paths one. Indeed $BD=1$ and the isolated word on ports four and five reads as one here. In the second run all other rows do the same. In this row $B$ receives $h^{-j}$ from the negative power and $C$ receives $h^{-j}$ from the commutators. Thus the slot is canceled on each of $B,C$ separately. The outer two head letters have trivial paths throughout this part.
* The inserted pair receives the same path on its two strands. The individual conjugations act on it as a pair. At the only step where it separates in the chosen second projection, its left member goes through the negative power and its right member through the commutators. Each receives $h^{-j}$. In every other projection both receive identity at that step.
* At the final reset each prefix pair in either run acquires two equal paths. Up to this point the first four ports have identity comparison paths, the diagonal pairs have identity comparison paths and the inserted pair has equal comparison paths. Taking the inverse paths of the first reset on the left and the second reset paths on the right preserves equality within each pair.

Thus the claim holds for $F$. This argument uses equality of group elements, with no assumption about commutation inside a meridian centralizer.

## Closing the tour

Conjugate the braid by the suffix rotation, giving $\rho^{-1}F\rho$. The first letter of the unrotated suffix is $x^{-1}$ in both runs. Its rotation path is $x$ in both, and its path and its partner's path in $F$ are one. Hence the two rotation paths on this strand cancel. In the prefix, comparison paths still agree within pairs. In the suffix, the first and last paths are one, and the remaining paths agree in consecutive pairs starting at $s+1$.

Let $D$ be the common path at ports one and two. The first label changed from $M=x^{-1}$ to $x=M^{-1}$ in the prefix reset, so $D^{-1} M D=M^{-1}$. The final rotation $\beta$ contributes just $x^{-1}=M$ on strand one, which passes under all the other letters of the product-one tuple. In the tour $1,n,n-1,\ldots,2$ all suffix paths and all remaining prefix pairs except the first cancel by opposite traversal. The normalized tour is therefore $D M D^{-1}=M^{-1}$.

The actual raw product is $M^{-2N-1}$. The writhe of $\beta$ is $-1$ since the first downward strand passes under $n/2$ upward and $n/2-1$ downward strands. The inverse and forward copies of $W$ cancel in writhe since the middle power is pure. That power is on opposite directions, since $W_0$ is pure and $\rho$ misses those two ports. It contributes $-2N$. Thus the raw product is exactly $M$ raised to the oriented writhe. The preferred correction gives one as claimed.

[periphery.py](periphery.py) checks the raw paths on literal diagrams. For its pair comparisons the two sets of internal normalizations cancel on the same physical strands, since the individual powers are pure and their enclosing inverse routes are reversed. Only strands two and three need a correction from the middle slot. The test also computes the whole preferred longitude without any normalization.
