# Adaptive affine and bounded-depth queries on one printed cube

**UNIFORM · [uniform obligation](../../../../../../OBLIGATIONS.md) · candidate.** Fix locality two. At each sufficiently large vertex width there is one family of promised prints of the same length $N$, containing both colours. Fix $`d\ge 1`$ and $`a\gt0`$. A reader chooses each new question from the length, advice and earlier replies. It may alternate at will between

* one arbitrary affine bit of the whole print over $`\mathbb F_2`$, and
* one Boolean circuit on the whole print of size at most $`N^a`$ and depth at most $d$, counting unbounded AND and OR levels with free NOT gates.

Charge one reply per question. Let $r$ bound circuit replies on any path and $k$ bound the **rank** of all affine replies there after substitution of the print, disregarding constant offsets. Bounding the number of affine replies by $k$ suffices. Allow arbitrary decoding and arbitrary nonuniform choices at each length. Advice is fixed before seeing the input. A decoder gets the transcript and the fixed information only.

## Result

Put $`D=N/(\log_2 N)^{d-1}`$. There is a positive $`c_{d,a}`$ such that whenever

```math
k+r\le c_{d,a}D ,
```

disjoint pairs cover at least a fraction $`1-2^{-\Omega_{d,a}(D)}`$ of this family. **Each pair has opposite colours and exactly the same transcript, with at most $k+1$ printed bits changed.** A straight total-count version follows by charging every affine answer. The finite estimate below also charges the number of distinct circuit lists separately.

* For **zero error**, even one pair rules out a correct reader on the entire promise. This also rules out zero-error random mixtures with a common worst-case budget, by averaging the distributional bound.
* For **distributional error**, take uniform free wiring bits on this cube. A decoder misses at least one point of each pair. Its error is at least $`(1-2^{-\Omega_{d,a}(D)})/2`$. This holds with arbitrary randomness independent of the input, even revealing those coins, by fixing them and averaging. A matching can depend on the fixed coins. The claim does not assert a single pair for all choices of coins or advice.

The order of **total** replies is sharp on this family. The pure affine cost is larger for $`d\gt1`$. [Separate budgets and controls](budgets.md) give the exact affine cost, a stronger split at depth one and the scope of the upper bounds. [Larger affine budgets](split.md) treats fresh depth-two tests at each node, finite pools at any fixed depth and pools that change with the history. [Comparisons and replay](comparison.md) gives the exposure record, verification boundaries and adverse examples. No reduction of arbitrary clocked programs to these readers is known here.

## The shared print

Use the [published MASS quadratic face](https://github.com/amcnamara/research-complexity/blob/ae966ef7e9271dda927056d610b1e4696ee31d4c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/face.md#a-face-with-a-small-circuit). For width $m$ choose the largest power of four $`U=2^b`$ with $`9U+3\le m`$. There are $U$ independently chosen $`b`$-bit addresses. Put $`n=Ub/2`$. At locality two use two distinct binary coordinate names and four table bits in every row of each of the two maps, padding unused arguments with fixed dummy names. Then

```math
N=2m(2\lceil\log_2 m\rceil+4),\qquad\space
n=\Theta(N).
```

For each address store its $b$ bits once as the low name bits of a read from an aligned block of $U$ coordinates. Collect alternating bits of the addresses into $`x,y\in\mathbb F_2^n`$. All other printed positions are constants. The initialization array at address $u$ contains $`\bigoplus_{i=1}^{b/2}u_{2i-1}u_{2i}`$. Thus the forced colour is

```math
Q(x,y)=x\cdot y\pmod 2.
```

For clarity, the construction uses $`U+1+2U`$ ordered cells with progress, value and temporary bits. Put the final value first in the vertex. Write $`(p,z,w)`$ for the preceding input cell with sentinel $`(1,0,0)`$. The successor initializes array cell $i$ with $`(p,p\land c(i),0)`$ for the array $c$ above, resets with $`(p,0,0)`$, then for each address $u$ writes $`(p,z,p\land z_u)`$ and $`(p,z\oplus w,0)`$, each using its own preceding cell. Here $`z_u`$ denotes the array cell's input value with name $U+u$. The predecessor retains a cell exactly when its next progress bit is one, clearing the last cell. Both maps clear spare coordinates.

In a mutual tail $`P(S(v))=v`$, the retention test for each nonfinal cell is its own progress bit. The last cell and spare bits are zero. Inactive cells vanish, active cells require an active predecessor or sentinel, and their data are forced in order. Every proper active prefix advances by one cell with the rest zero, and the predecessor reverses it. This enumerates all mutual edges. Zero is a valid blue source, its predecessor is zero, and the full prefix is the only other endpoint. Its value XORs exactly the selected array entries. This proves the [promise](../../../../../../CONTROL.md) for *every* free input, including zero and a single active pair. The two halves are visible even to adaptive tests on the original full print.

## A finite estimate

Contract any affine question whose linear part is in the span of earlier affine questions on its path. Its answer including offsets can be reconstructed from those replies, preserving the original transcript. This leaves at most $k$ affine nodes on each path. Ignore impossible branches. Let $`P_0`$ count remaining terminal paths and $C$ count distinct nonempty **lists of circuits** obtained by recording the ordinary questions on those paths in order. These lists are fixed before sampling any inputs, including where later questions depend on earlier affine replies. We have $`C\le P_0\le 2^{k+r}`$. Empty lists need no simplification.

For $`r\ge1`$ set

```math
s=\lfloor N^a\rfloor,\qquad\space
L=\lceil\log_2(2+2r(s+1))\rceil,\qquad\space
\gamma=2^{-(d+11)},\qquad\space
p=\gamma^d/L^{d-1},\qquad\space
\mu=np.
```

For any positive integer $t$ the fraction left unmatched can be bounded above by

```math
4C\,2^{r-5t}\space
+P_0\,\Pr[\mathrm{Bin}(n,p/2)\le dt].\space
\qquad (1)
```

Here $`\mathrm{Bin}(n,p/2)`$ denotes a binomial random variable. The first term pays for simplifying lists. The second pays for the actual path having an affine span too close to the label. It contains **one** path count. Inserting a second exponential for all combinations of the affine constraints would lose the rank cancellation below.

### Simplify before imposing any affine answers

Choose $y$ uniformly. Holding $y$ fixed turns the answer into a linear form on $x$. Each affine question has the form $`u\cdot x+v\cdot y+c`$. Each circuit remains in the stipulated class.

Apply the [common-tree estimate for one fixed list](https://github.com/amcnamara/research-complexity/blob/6ab169feda65720c18191ede0d448fc44b82894f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-menu/matching.md#from-gates-to-a-full-transcript) to the $x$ coordinates only. Use one global sequence of independent restriction stages on all lists, with survival probabilities $`\gamma`$ followed by $`d-1`$ copies of $`\gamma/L`$. The final live set $J$ has independent inclusion probability $p$. We may couple these stages with a uniform $x$ by choosing all survival coins independently first, fixing lost coordinates to their values in $x$ and leaving the rest unread.

Specifically, a fixed list of at most $r$ circuits fails to admit the constructed common decision tree of depth below $dt$ with probability at most $`4\cdot 2^{r-5t}`$. Here is the accounting from the [one-stage counting proof](https://github.com/amcnamara/research-complexity/blob/6ab169feda65720c18191ede0d448fc44b82894f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-menu/matching.md#one-stage-of-the-restriction-argument). At stage $j$ there are at most $`2^{(j-1)t}`$ previous leaves. Gate DNFs up to complement have width one at the first stage and at most $L$ later. Intermediate lists contain at most $rs$ gates, hence at most $`2^L`$, and leave individual trees of depth below $L$. The final stage requires constant outputs and pays a factor $`2^r`$ for sorted output indices. The per-leaf failure bound is at most $`2^{r+1}(128\gamma)^t`$, and $`128\gamma=2^{-(d+4)}`$. Summing over stages and leaves yields the estimate. The counting step works for any $`t\ge1`$, independently of the size conditions used for asymptotics in that earlier application.

Union over the $C$ lists. This gives the first term in (1), uniformly in $y$. At this point **no affine answers have been conditioned on**. In particular we did not apply switching to an arbitrarily correlated affine source.

### Pay only for the path actually taken

For a fixed terminal path $`\pi`$ let $`W_\pi`$ be the span of its masks $u$ on the $x$ half **before** restriction. Write $`h=\dim W_\pi\le k`$. Call this path close for $`(y,J)`$ if

```math
\min_{u\in W_\pi}\big|\{i\in J : y_i\ne u_i\}\big|\le dt.
```

For any particular $u$, the count on the left before minimization has distribution $`\mathrm{Bin}(n,p/2)`$. This uses the independence of $y$ and $J$. A union bound costs $`2^h`$. Yet for **each** fixed $`(y,J)`$, at most a $`2^{-h}`$ fraction of all $x$ can take this path. Indeed the affine replies written on the path already impose a system of rank $h$ on uniform $x$, possibly inconsistent. Ignoring the circuit replies only enlarges that event.

Thus the probability that the actual path is $`\pi`$ and is close is bounded by the binomial tail alone. This estimate is unconditional on switching success and on any values of $x$ outside $J$. It is essential here to use the original $`x`$-rank in **both** factors. Summing over paths gives the second term in (1).

### Pairing within each surviving part

Fix the survival coins, $y$ and the assignments outside $J$. Discard a slice where a list failed. For any path that is not close, use its list's decision tree, with the trivial tree for an empty list. Keep leaves whose ordinary answers match the prescribed answers. In each such leaf retain precisely the points satisfying the path's affine equations. Every retained point really follows that path by induction on the replies. Conversely every point on an eligible path occurs in one retained leaf of its own tree. Consequently the nonempty retained sets are disjoint affine spaces even when different paths use incompatible sets of queries.

The tree has queried fewer than $dt$ positions. Write $I$ for the remaining coordinates in $J$. The label on this leaf is a constant plus $`y_I\cdot x_I`$. The form $`y_I`$ lies outside the restriction of $`W_\pi`$ to $I$. Otherwise some $`u\in W_\pi`$ would agree with $y$ throughout $J$ except possibly at the queried positions, contradicting the distance test. The equations on $I$ have some rank $`h'\le h`$.

Choose a basis of those rows and append the label row. The enlarged matrix has full row rank $`h'+1`$, so the vector with zeros on the basis and one on the label lies in its column span. A column basis expresses it using at most $`h'+1`$ columns. Thus a single translation by a vector supported on at most $`h'+1`$ positions preserves all answers and changes the label. Apply the same translation throughout the retained affine space. It is an involution without fixed points. Because every variable occurs in just one print position, the distance bound is also a bound in the original print.

For fixed survival coins all slices over $y$ and outside assignments are disjoint and of equal size. The expected uncovered fraction over coins is bounded by (1). Some **one choice** of coins therefore gives the claimed matching. This averaging never selects a fresh restriction for each input.

### Scale

For $`1\le r\le N`$ we have $`L=O_a(\log N)`$ and $`\mu=\Omega_{d,a}(D)`$. Take $`t=\lfloor\mu/(4d)\rfloor`$. The binomial mean is $`\mu/2`$, so the tail is at most $`\exp(-\mu/16)`$ by the multiplicative Chernoff bound. Choose the constant in the result so that $`k+r\le\mu/(64d)`$. Using $`C\le P_0\le 2^{k+r}`$ in (1) gives $`2^{-\Omega_d(\mu)}`$. With no circuit questions take all $x$ bits live and no tree queries. The same distance argument then gives $`P_0\,2^{-n}`$ directly.

[Toggle.lean](Toggle.lean) checks the sparse column argument, separation by a vector in the common kernel, the translation and the finite counting inequality that cancels the number of masks against the fraction of possible inputs. In that last inequality the first sample is $x$, the second is $y$ together with the survival coins, and the finite mask set has size $`2^h`$. All survival probabilities are rational and can be sampled from a finite uniform space. The counting lemma assumes the two cardinality bounds proved above. Neither the graph construction nor switching, the tail estimate or the asymptotics are formalized here.
