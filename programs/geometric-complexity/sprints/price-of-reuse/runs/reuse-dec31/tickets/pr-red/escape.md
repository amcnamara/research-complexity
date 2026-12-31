# The same bodies admit cubic switch scores after a count projection

**RED · [faces](../../../../../../OBLIGATIONS.md) · author result.** A change of encoding can reverse the outcome of **both** [diagonal tests](../../../../SPRINT.md) on one fixed pair. It can even do this with a single positive inequality paying on an entire list of disjoint switches. Installing the example costs cubic order. There is **no** unrestricted lower-bound gain.

Let $`D=n(n+1)/2`$ and take any initial pair of lifts of $Q$ and $`Q+C_n`$ of combined size $s$, with free equations, arbitrary real coefficients, affine outputs and possibly unbounded fibers. Count each inequality once. For every sufficiently large $n$ there is a common addition and a product presentation of the resulting bodies, valid at all real objectives, with the following properties.

| Test on these bodies | Result |
|---|---|
| Any mixture of signed, pinned ordinary comparisons covered by [the face test](faces.md), even after arbitrary replacement | Both scores at most $`O(D\log D)`$ |
| One common count face projected onto $`C_k`$ with $`n-k=\lceil\log_2(n+1)\rceil`$, using those same product lifts | Both scores at least $`N/2=\Omega(n^3)`$ on actual first-stage switches |
| Same face and layout after changing only the positive lift to its direct facet description | No switch at any stage under any legal choice. At least $`2^d`$ positive rows are charged |

Here $`d=2\lfloor k/6\rfloor`$, $`q=\lfloor(d-1)/15\rfloor`$, $`N=q^3`$. The first two lines use an installation budget of

```math
                  s+4N+6+2g+2L,                                    \qquad (7)
```

where $`g=O(D)`$ and $`L=O(D\log D)`$. The last line does not preserve this budget. An unconditional starting example is a point $Q$ with the simplex on all $`2^n`$ words as positive lift. It is expensive. If a starting sequence with $`s=O(D\log D)`$ exists, (7) is below $`n^3`$ eventually since $`q\le n/45`$. If (7) exceeds the cap, the starting cost already exceeds $`n^3-4N-6-2g-2L`$. Ordinary padding before this construction is allowed by replacing $s$ by $`a+2b`$ for original sizes $a,b$.

## 1. A binary table with one-hot row data

Use triples $`x=(a,b,c)`$ and $`y=(d',e,f)`$ from $`[q]^3`$. Write $`[P]`$ for an indicator. Put

```math
\begin{aligned}
 J_{xy}={}&1-[a=d',b\lt e]-[b=e,c\lt f]\\[0pt]
          &-[c=f,a\lt d']-[a\ne d',c\gt f].
\end{aligned}                                                       \qquad (8)
```

The four subtractions are mutually exclusive in a given direction. On a distinct pair with equal first coordinates, compare the second coordinates and then the third. If the first coordinates differ, compare them when the third coordinates agree, and use the last indicator when those differ. At least one direction subtracts one. Thus $`J_{xx}=1`$, $`J_{xy}\in\{0,1\}`$ and $`J_{xy}J_{yx}=0`$ off the diagonal.

This is the complement of an ordered biclique construction at parameter two from [Shigeta and Amano, v2, Theorems 1 and 2](https://arxiv.org/pdf/1311.6192v2#page=3). Their orientation of an overlap uses opposite directions. The displayed case is proved directly. The binary separation is prior work. We use the fact that each indicator can be evaluated from **two** of the three one-hot banks.

Fix the initial exposing price (6) of [the face test](faces.md). Let $`\pi`$ keep the first $k$ bits and pairs. For a retained word write its completion on the face by appending the binary Hamming weight. The completion of zero is zero in bit coordinates. For distinct retained labels $i,j$ the completed two-bit point minus the two completed singleton points has price zero and projects to $`E_{ij}`$. Denote this ambient displacement by $`D_{ij}`$.

Make three data banks of $q$ bits each. A start mask $`A_x`$ uses one bit for each digit. For each column $y$ form an ambient vector $`v_y`$ by assigning coefficients on cross-bank $`D_{ij}`$ as follows, times a common scale $`T\ge1`$.

| Banks | Coefficient at the indicated row digits, before scaling |
|---|---|
| First and second | $`1-[a=d',b\lt e]`$ |
| Second and third | $`-[b=e,c\lt f]`$ |
| First and third | $`-[c=f,a\lt d']-[a\ne d',c\gt f]`$ |

The coefficient of a data pair in each payload reading $`F_j`$ is the indicator that both bits lie in the mask. In $G$ it is twice this indicator. Thus all start payloads evaluate $`v_y`$ to $`T J_{xy}`$, and the closing reading gives twice that.

## 2. Actual switches and the auxiliary points that must stay feasible

Add the following disjoint data banks. This specifies the rest of each start mask, the end masks and the disjoint probes.

* One anchor belongs to every start.
* Three more copies of the three digit banks use the same one-hot bits in the start mask. For each $y$, let $`B_y`$ consist of the anchor and the **complement** of these three copies of the code for $y$ within the copy banks.
* On three fresh digit banks use the one-hot code for $y$ as the entire end mask $`Y_y`$.

These use $`15q+1\le d`$ data bits including section 1. All starts and ends are distinct. The start probe uses the empty data subset. The end probe uses $`B_y`$, disjoint from its own mask. Their first register is one, payload is the first unit vector and other registers are zero. Denote their ambient completed points by $`c_0,c_y`$ respectively. The number of hits is

```math
 h=|A_x\cap B_y|=1+3\,\mathrm{dist}_{\rm Ham}(x,y).
```

In particular $`c_y`$ has zero target loss at its paired start. All paths take empty masks after the first stage.

Add this same polytope to both bodies, adapting [CYCLE's interval construction](../pr-cycle/switches.md) at `2bda9285f62a6d53c44ee59fa98c12120d0f54e3` to the zeros in (8).

```math
        U=[0,c_0]+\mathrm{conv}\{0,v_y,v_y+c_y-c_0:y\in[q]^3\}.
                                                                    \qquad (9)
```

The whole addition ties at the initial exposure. One interval and a simplex on $`2N+1`$ points cost $`2N+3`$ inequalities on **each** side. Signs in the data representation are allowed. The three scores of the extra translated vertex at start $x$, in order of first payload, other payload and closing step, are

```math
 TJ_{xy}+(h-1)(h-2)/2-1,\quad TJ_{xy}+h(h-1)/2,\quad
 2TJ_{xy}+(h-1)^2-1.                                                \qquad (10)
```

All are nonnegative. At $`h=1`$ the table entry is one. Otherwise $`h\ge4`$. This is why a probe with just one distinguishing bit cannot simply be used in (9) when a cross is zero. All $`v_y`$ have nonnegative scores. At every chosen end the features are ignored and both probe words have zero hits. Thus $`v_y`$ and $`v_y+c_y-c_0`$ have zero score at every end substep. The interval direction has nonnegative score everywhere on these paths and score one at each first payload. Later stages read zero on all the displayed points. We can take the zero contribution from $U$ throughout each start and $`v_y`$ with zero interval coordinate throughout each end. These choices work for any sufficiently separated cumulative scales.

## 3. Put the other summands on the same pair

First install the [midpoint polytope](midpoints.md) at cost $g$ per side for the fixed retained layout. Call the resulting bodies the background. On their initial faces let $W$ bound the oscillation of every first start price on the background negative body, using the retained coordinates. Choose $`T=4N^2(1+W)`$ in (9). **Last**, add the signed permutahedron image of [the face test](faces.md) with $M$ chosen on the two bodies now including (9). This costs $L$ per side and yields the ordinary ceiling. Its unique winning point at (6) contributes zero loss throughout the retained experiment. This order of choices is possible because (6) does not depend on $M$.

Restrict all lifts by the single initial face equation on each body, then project. No new inequality is charged. Fix any terminal background optimizers for the indicated paths and any fixed lifts of the resulting negative columns, using the product choices in section 2. A sufficiently large multiple of each preceding price implements all the successive minima by the finite vertex comparison. Each background optimizer wins at every preceding price on its path.

**One original positive payer.** In the background positive lift use a preimage over the corresponding background negative point plus the completed zero word. It exists by Minkowski addition and the common exposure. Use the unique minimizing permutation component. In (9) set the interval parameter $`s_0=1`$ at every selected positive probe, and the hull component to zero at the starts and $`v_y+c_y-c_0`$ at end $y$. These are exactly the required translated outputs. They are common columns for every price. Any coincident requested output can keep one prescribed preimage with $`s_0=1`$. Complete the remaining columns consistently.

Use optimal product multipliers. At every first price the physical lower inequality $`s_0\ge0`$ has multiplier one. Its payment is one on the selected probe, so it survives the retention threshold. Even when using the whole ambient price, the initial exposure term vanishes on the interval. At every first mask the first payload has this same coefficient, and all subsequent unit probes on its descendants win that earlier price, so that position cannot pay again on such a probe there. Order ties with $`A_x`$ immediately before $`Y_x`$ for every $x$. This gives disjoint intervals on **one** row. Each end has precisely one hit at its start. No historical pruning or high-probability claim about this family is required.

Let $A$ be the whole crossed loss table, evaluated with start prices and the chosen negative end columns. By support additivity and section 2,

```math
                 A_{xy}=T J_{xy}+D_{xy},\qquad 0\le D_{xy}\le W,   \qquad (11)
```

where $`D_{xy}`$ is the background loss. Every diagonal covers the unit demand. The negative simplex position for $`v_x`$ alone can pay one there, since its slack is one and its multiplier $T$ at that start. Any legal split leaves (11) unchanged. The positive interval is a single inequality, and the negative coordinates of the simplex are charged separately. No charge of $N$ to the interval is inferred.

## 4. Both optimized tests can use this selection

For distinct indices at least one cross is at most $W$, the other at most $`T+W`$. The diagonals are at least $T$. Hence $`K_{xy}\le W(T+W)/T^2\le 1/N^2`$. Uniform probabilities give energy at most $`1/N+1/N^2`$. For any nonnegative product dominated entrywise by $A$, let $`r_x`$ be its diagonal divided by the corresponding diagonal of $A$. Then $`0\le r_x\le1`$ and $`r_x r_y\le 1/N^2`$ for distinct indices by the product identity. At most one fraction exceeds $`1/N`$, so their sum is at most two. Uniform weights $`1/2`$ are feasible in (3). This proves the second line of the table.

The [midpoint result](midpoints.md) applies in the presence of (9) and the last addition. It proves the third line, even though the numerical table can still be read on the same projected points. In that presentation those entries no longer come with the required original positive witnesses. Choosing the zero hull point at the ends instead would also drop the contribution of (8) in (11). That choice does not justify keeping the interval witnesses. For a point background without the midpoint polytope the resulting negative demand would vanish.

**Boundary.** The comparison distinguishes a change of exposed face from a change of lift and a change of optimizer. The construction spends $N$ separately purchased positions on one part of the negative simplex alone. In fact [subadditivity](addition.md) charges any added factorization in full. To prove a win by these scores one needs the large family on the retained input itself, or a replacement whose cost can be bounded in terms of that input with enough saving in the final substitution.

## Checks

[Switch.lean](Switch.lean) proves the diagonal, binary and crossed-zero identities of (8), nonnegativity in (10) and a scalar bound with the smaller cross at most $`T/(4N^2)`$ and the other at most $`2T`$. Lean 4.19.0 at trust zero reports only standard axioms (`propext`, `Classical.choice` and `Quot.sound` across the five statements). [Exact replay](escape.py) checks all crosses for $`q=2,3,5,10`$, including one million at the last size. It constructs the 27 ambient pair directions and 27 positive translations for $`n=188`$ and checks their count equations. The geometric proof, product lifts, simultaneous choices and cost comparison are by hand. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-red
python3 -B "$d/escape.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switch.lean")
```
