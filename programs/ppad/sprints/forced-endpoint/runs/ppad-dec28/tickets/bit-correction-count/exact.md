# Disclosing the exact total cancellation

Even reporting the **actual** total number of within-box cancellations need not reduce the quadratic worst case. This strengthens the [cap comparison](result.md#how-much-cancellation-is-needed). Use the same signed promise, fixed southwest colour and label-only access. Reveal

```math
C=\sum_D \frac{F_D-\lvert Q_D\rvert}{2}
```

in setup for free, with $`F_D`$ the number of full triangles in box $D$ and $`Q_D`$ its charge. The report is one global sum. It gives no locations and no individual counts.

For integers $`C\ge2`$ put

```math
D_0=2^{\lfloor\log_2(S/16)\rfloor},\quad
R=C-1\le D_0^2,\quad
L_*=\min\left(\lfloor S/108\rfloor,\left\lfloor\sqrt{R/(4p)}\right\rfloor\right).
```

Use $`L_*`$ for $L$ everywhere in [the parameters and size conditions](result.md#exact-claim). Under those conditions (1) holds unchanged, even for representations specialized to this exact value of $C$. In particular this gives $`\Omega_{p,r}(C)`$ for growing $C$ throughout the indicated range at fixed budgets, including choices $`C=\Theta(S^2)`$. The upper bound is $`7(2C+1)`$ by subset copies. No claim is made about totals beyond the displayed range in the exact-report model.

## Keeping the report fixed

Use [the tiles, bands and slots](geometry.md) at the smaller size, padded by $2$ as for a cap. Always use the supplied construction first. In the upper left box $A$ keep the fixed supplied pair, and add $R$ more diagonal pairs indexed from zero, each in background $2$. In coordinates relative to the southwest corner of $A$ their southwest vertices are

```math
\big(4+4(i\bmod D_0),\ 4+4\lfloor i/D_0\rfloor\big),
\qquad 0\le i\lt R .
```

These are at most $`S/4`$ in both coordinates, separated from each other, from the supplied face near the center and from the seam slots. Each pair uses southwest $0$ and northeast $1$. The only full faces there are the two on the diagonal, opposite in sign. Erasing a pair sets both vertices to $2$. The pure upper slot terminals add no cancellation with one another. With $f$ lower cancellations **erase exactly** $f$ of the extra pairs to make the total $C$. Erasures do not affect any port or the supplied parity.

1. All site controls have $f=0$. The empty-top replay argument holds with the pairs in place. For each lower layout keep its erasures unchanged while inserting one or three top slots. The auxiliary input still has the same reported number. The upper left box is occupied and neutral on this auxiliary input only.
2. To force a raw blue vote on a site control, add the two unseen exits as before. The two seam tiles in $X$ at the switch were blank, since the control turns west on row one and rises strictly to the west of the last column. The two new negative terminals in $X$ coexist with its one positive terminal. The two new terminals in $Y$ are positive. Hence $f=1$. Erase one extra pair unseen by setup, the raw test and the putative accepting flip. There is room since $`R\ge 4pL_*^2\gt p+r`$.
3. For the protected-region argument assign each ordinary column $k$ a distinct extra pair missed by the chosen setup and raw test. This is possible since $`R-p\ge n-1`$. On permutations and returns $f=0$. On deleting $k$ the two sinks and one source in $Y$ give $f=1$. Erase the assigned pair exactly when $`P(k)=n`$. Any label in this reserved area needs at most **one inverse read**, within the two-record budget. For a given deletion the two permutations in the exchange erase the **same** pair. A return still changes just the missing forward record. Thus the compulsory hit and all its constants survive.

## One family for the final count

Split the extra indices into $`2p`$ consecutive disjoint blocks of length $`\lfloor R/(2p)\rfloor`$, leaving the remainder alone. On a mixed board with arbitrary internal edges, cancellation below is confined to $X$ of charge negative one, with at most $`4L_*^2`$ full triangles. Hence

```math
f\le 2L_*^2\le \lfloor R/(2p)\rfloor .
```

Choose one block uniformly, independently of the internal edges and switch. Erase its first $f$ pairs. The switch index still selects both lower exits and the upper singleton. This distribution is independent of the transcripts.

A vertex query can meet at most one of the three kinds of support, namely a lower switch, an upper slot or an erasure block. The lower switches end below the top of their boxes, the slots start above the bottom of theirs and the blocks are far to the west. Forbid the corresponding switch index or the entire erasure block choice even when the actual erasure might be shorter. Each query forbids at most $`1/(2p)`$ of the joint choices since $`M\ge 2p`$. Thus at least half remain after $p$ observations. Matching at most $`4p`$ internal bits suffices as before. Apply [the same counting lemma](Area.lean) with the slot type now the product of switch and block. The proof of (1) goes through.

An algorithm given no supply could ignore the extra supplied information on these same legal grids. The result therefore holds also with no supply. The extra diagonal pairs remain part of the grid in this version.

## Reporting the full-triangle population instead

A second variant gives the exact **global number of full triangles** $`2R+3`$ as the only extra count. This variant does not supply $C$. Retain $`R\le D_0^2`$ and use

```math
L_*=\min\left(\lfloor S/108\rfloor,\left\lfloor\sqrt{R/(8p)}\right\rfloor\right)
```

with all the same size tests. Again (1) holds. Start with one control triangle below and $`R+1`$ diagonal pairs above, counting the supplied pair. Make these adjustments.

* Reserve one of the $R$ extra pairs for each of the $M$ top slots. Erase it exactly when its slot is used. This cancels the two new terminal faces of that slot in the unsigned count. Include both of the erased vertices in the slot support. These enlarged supports are disjoint, as needed for the empty-top argument.
* With $F$ full triangles below, erase another $`(F-1)/2`$ pairs from unreserved positions. This number is zero on controls, permutations and returns. It is one on a deletion, paid by the assigned inverse record as before. On a switched site control it is two, since there are three faces in $X$ and two in $Y$. Choose two unobserved positions for that comparison.
* On the final mixed layouts the additional number to erase is at most $`2L_*^2+1`$, since $`F\le4L_*^2+2`$ and $F$ is odd by total lower charge one. Use the same random block argument on the unreserved positions. There is room because

```math
R-M\ge 8pL_*^2-M\ge 2p(2L_*^2+1).
```

The slot erasures and random blocks use disjoint positions, so each vertex still rules out at most $`1/(2p)`$ of the joint switch and block choices. These changes keep the report fixed on every legal comparison including all one-slot and three-slot completions. They do not establish the same conclusion with both global reports simultaneously.

## One local bit

In contrast, the single bit indicating positive cancellation **inside** $X$ suffices for a budget of one correction. A positive bit certifies participation, so expose the candidate ports [as in the upper bound](result.md#matching-upper-bound-and-what-changes-it). With a negative bit use the subset graph, voting by the face sign and half throughout $X$ and by the named port and half elsewhere. Every full face in $X$ now has the sign of its box. Every other occupied box is pure. There is no need to detect a neutral candidate in this branch.

## Scope of the count

Here the erasure count can depend on the entire mixed layout. It is a parameter of a witness board in a finite counting argument. There is no step requiring a procedure to find it with few observations. In the [short-description variant](evidence.md#short-label-circuits) its value can be hardwired. Reporting separate cancellation counts in every box could expose the erasures, and the proof does not cover that report. The two global reports are different statistics since the sum of absolute charges can vary.
