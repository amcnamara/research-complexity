# A linear physical charge on the fixed product

Use [the fixed installation](placement.md) and [the model, cube and bins](orders.md). Fix **any** choice of its allowed private donors. In particular take the single choices giving at least $`\delta m!`$ good orders. Denote by $b$ the number of distinct mixed binary gates in the raw-input cones of the NOTs, stopping each path at the next NOT. Keep only raw coordinates varying on this donor cube to assign the task colors. With $`m=2M=\Theta_a(P/\ell)`$ and $`k\le\lceil\ell\rceil`$ we claim
```math
                       b=\Omega_a(P)=\Omega_a(m\log_2 m).
                       \qquad (8)
```
In fact this holds for $k=O(M)$. All wiring and task identities are fixed **before** the circuit and unchanged over every order. The exponent $a$ is arbitrary and fixed, with $a=8$ for the literal comparison. Constants below can depend on it.

This is a raw **path** statement about one full implementation, with arbitrary sharing, on a product using the permitted repetitions. It does not require a choice bit for each new setting of a gate. The proof uses correctness on other permission settings of the same map in addition to the positive restoration paths. After replacing a specific donor by constants and discarding wires irrelevant on the all-positive cube alone, these paths need not all survive. We do not charge a simplified circuit required to be correct only there.

## What to count

Retain only paths from copies of $`x_{jh},y_{jh}`$ with $`h\in I_j`$ as in [equation (7)](placement.md#permissions-and-simultaneous-demands). Color by private task, so there are two different colors for each $j$, and different pairs have disjoint colors. Every retained raw occurrence takes exactly its task's donor-to-top bit on the cube. Call a wire pure if just one such color reaches it, and mixed if at least two do. Wires with no such paths are uncolored. Use syntactic reachability throughout. The following charge is bounded by the claimed $b$, since enlarging the source set preserves mixing.

Take a **supply** to be a pure wire entering a mixed binary gate in the cut DAG, or a pure wire feeding a NOT directly. Use the union of the cones, so a single wire may be shared arbitrarily. Let $`b_0\le b`$ count distinct mixed binary gates with a pure input under this reduced coloring, and let $`q_0\le k`$ count pure direct NOT inputs. For task color $i$ let $`r_i`$ count distinct supplies from it. Then
```math
                     \sum_i r_i\le 2 b_0+q_0.
                     \qquad (9)
```
Within the test below, after clamping all the NOT outputs, each pure supply depends on **only** the list of one task. Indeed all raw positions outside the retained sets will be fixed independently of the list settings. This remains true with raw access at every gate. Equality of all supplies implies equality of every clamped NOT input by induction on the positive DAG. No bound is placed on later raw gates for the answer.

## Simultaneous opposing orders

Choose any order of each $`I_j`$, writing $`d_j=|I_j|\ge d=2s=\Theta_a(\ell)`$. Use the [three-tuple and zero-address witnesses](placement.md#a-robust-hard-comparison) in the private blocks, so the extra systems remain genuine constraints and $`z_j=0`$. For clarity enable exactly the indicated witness tuples outside the selected lists and set the retained permissions as follows. With one location $`t_j\in I_j`$ per pair, use
```math
             x_{jh}=[h\le t_j],\qquad y_{jh}=[h\ge t_j]
             \quad(h\in I_j)
```
in the chosen order. This is a word on the **same** physical permissions, with every copy set consistently. Call it the base word for $t$. The two lists intersect only at $`t_j`$. Thus all $`B_j=1`$ and the base word is in $X$. Deleting either one at the meeting disables $`B_j`$ and leaves the private witnesses intact. Such deletions can be combined over different pairs.

For a bin $J=[l,r]$ freeze the outputs of all NOTs to the complements of the digits of $l$. Use **one** such evaluation throughout the following definition.

* Let $`T^x_{jJ}`$ be the set of possible locations at which some pure supply of $`X_j`$ changes between a left prefix just short of the location and a left prefix including it. Define $`T^y_{jJ}`$ by the two right suffixes, with and without the location.
* Each clamped positive supply is monotone on its own chain, hence has at most one change. This includes an earlier selector controlling arbitrarily many internal gates. Put $`T_{jJ}=T^x_{jJ}\cap T^y_{jJ}`$ and $`u_{jJ}=|T_{jJ}|/d_j`$. Then
```math
            |T_{jJ}|\le\min(r_{X_j},r_{Y_j}),\qquad
            \sum_{j=1}^M u_{jJ}\le\frac{2b_0+q_0}{2d}.
            \qquad (10)
```
These sets can be completely different in another bin. Counting (9) once is enough for (10) in **each** bin.

Suppose the actual word $p$ at the base lies in bin $J$. For every $j$ with $`t_j\notin T_{jJ}`$ choose a side that misses this location. Deleting the meeting bit on that side leaves every clamped pure supply unchanged. This even holds for any subset of the chosen deletions simultaneously. No supply of that color reads a varied bit of another color in the clamped DAG.

Consequently all clamped NOT inputs stay fixed. In particular the positive comparison $`[p\ge l]`$ by folding from one at the proposed digits of $l$ remains true. Its correctness uses the first mismatch only. There is **no** assumption that the actual label equals $l$, that the clamped intermediate wires equal the real ones, or that the NOT outputs are physically reset by the decision. The true label cannot increase by a deletion, so it stays at most $r$. The entire resulting cube is still in the same bin.

All positions with $`t_j\notin T_{jJ}`$ now give free auxiliary permissions. Substitute one positive logical bit at the selected meeting coordinate and all its copies, with the other side fixed on. Those with $`t_j\in T_{jJ}`$ stay at one. If fewer than $`\eta_0 M`$ positions stay at one, the positive bin separator would solve [the robust hard comparison](placement.md#a-robust-hard-comparison) with size at most $`P^a`$. Its two tails include all required words of the cube since **both** signs are in the original disagreement. This is impossible. Thus with $`h=\lceil\eta_0 M\rceil`$ we have proved the deterministic covering condition
```math
         \text{for each }t,\quad
         \#\{j:t_j\in T_{jJ}\}\ge h
         \quad\text{for its actual bin }J .
         \qquad (11)
```
Here and below $`\#`$ denotes cardinality. The orders of the lists and their meeting locations serve only for testing. The implementation gets the raw masks alone.

## Count a physical gate only once

Draw the $`t_j`$ independently and uniformly on their respective lists. For a **fixed** bin, membership in its sets is independent across the pairs. There is no independence claim conditional on the actual bin. Union over the $h$-subsets and then over all bins in (11) gives
```math
  1\le\sum_J\sum_{\substack{A\subseteq[M]\\ |A|=h}}
                      \prod_{j\in A}u_{jJ}
    \le\sum_J\frac{(\sum_j u_{jJ})^h}{h!}
    \le (D+1)\left(\frac{e(2b_0+q_0)}{2dh}\right)^h .
    \qquad (12)
```
The middle inequality follows by retaining the distinct-index terms of a power. For a nonzero denominator,
```math
            D+1\ge
          \left(\frac{2dh}{e(2b_0+q_0)}\right)^h,\qquad
          2b_0+q_0\ge\frac{2dh}{e}\,2^{-k/h}.
          \qquad (13)
```
A zero denominator contradicts (11). As $`dh=\Theta_a(P)`$ and $`h=\Theta_a(P/\ell)`$, this proves (8), even for $k=O(M)$ and thus for any fixed multiple of $`\ell`$. The count includes no multiplicity for opposite choices, control values or restoration orders. A different bin is allowed to use every one of these same physical gates with an entirely new specialization.

For an additional form, put $`\mu_J=\sum_j u_{jJ}`$. For $`z\ge1`$ the chance of at least $h$ hits on this fixed bin is at most
```math
                         z^{-h}\prod_j(1+(z-1)u_{jJ}).
```
In particular some bin has $`\mu_J\ge h-\sqrt{M\ln(D+1)/2}`$. Indeed the logarithm of each factor at $`z=\exp(\lambda)`$ has derivative $`u_{jJ}`$ at zero and second derivative at most $1/4$ since it is a binary variance. For $`\mu_J\lt h`$ choose $`\lambda=4(h-\mu_J)/M`$, giving probability at most $`\exp(-2(h-\mu_J)^2/M)`$. Union over bins proves the assertion. Thus if $`\log_2(D+1)=o(M)`$, (10) requires
```math
                       2b_0+q_0\ge 2d(h-o(M)).
                       \qquad (14)
```
Moreover, in that same bin a positive fraction of pairs have $`u_{jJ}\ge\eta_0/2`$. Each such pair has $`\Omega_a(\ell)`$ different supplies from **each** private task changing in this one specialization. At logarithmically many NOTs only a negligible number can be direct NOT inputs.

These arguments can charge an arbitrary subset of mixed gates at a physical cut. If $g$ of the mixed gates with pure input are paid, let $r'$ count all other distinct pure supplies into unpaid gates or directly into NOTs, including raw bypasses. Replace $`2b_0+q_0`$ in (10)–(14) by $2g+r'$. Omitting unpaid paths would lose the implication from the pure wires to the clamped inputs. Fan-out, later signed work and bypasses outside the NOT cones do not restrict the argument.

## Interval consequences

For every $`1\le f\le\ell`$, the price condition
```math
                2g+r'\ \le\ \frac{2dh}{e}
                        \left(\frac{\ell}{Pf}\right)^{1/h}
```
suffices for $`D+1\ge Pf/\ell`$ by (13). A stronger sufficient test when $D$ would be small follows from (14) with its explicit square root. A deficit from $2dh$ of at least $`2d\sqrt{M\ln(Pf/\ell)/2}`$ forces the same conclusion. Thus arbitrary unbounded gains, midpoint and endpoint all have explicit conditions at one fixed degree. Even a sufficiently small fixed fraction of $P$ in total paid and bypass cost would force exponentially many bins in $M$. These conditions are **excluded** at short NOT budgets by the physical bound itself. In particular a linear mixed cost is compatible with the eighth power. It gives no unrestricted lower midpoint.

For the same individual choice of donors, the [permutation bounds](orders.md) still apply if it gives the stated fraction of good orders. We used additional masks of that very installation to turn the clamped information issue into a physical lower bound. This pricing method needs a robust auxiliary comparison controlled by opposing permission lists. It does not convert the clamped count of an arbitrary prescribed, unaugmented product into that many physical gates solely from the restoration paths.
