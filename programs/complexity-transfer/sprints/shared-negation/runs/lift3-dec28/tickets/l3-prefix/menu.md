# Choosing the products before the circuit

**Candidate converse to [the change of selection](switch.md).** There is no fixed finite menu of eligible products on which one can always obtain a growing gain by choosing *any* strictly descending positives in the fresh-block experiment. The obstruction allows changing the order and stopping early. It even allows skipping the negative comparisons entirely.

Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` with the full two closures and unchanged ordered split graph, singleton charge, deterministic zero error, physical binary AND and OR, unary NOT including input complements, free fan-out, constants, inputs, depth and wires. Put $`\ell=\log_2 P`$. Supply $`1\le F=o(\ell)`$ products before choosing the circuit. In each, disjoint logical blocks with positive tops are mapped by one substitution of uncomplemented wires and constants to the ports. Require correct signs on all relevant completions and hardness against $`P^8`$ monotone gates per block. The products may overlap arbitrarily with one another.

At every sufficiently large order there is one separator with $`O(P^6)\le P^8`$ physical gates and $`k\le\lceil\ell\rceil-16`$ NOTs such that **on every supplied product** the following holds. Start at top and change each fresh block at most once to a positive. Permit any subset to be fixed at positives before starting. Score any subsequence of strictly descending actual transcripts with any nonnegative function of the first $j$ bits of positive uniform mean $W$. Write $L$ for the number of scored words and $\alpha$ for their average. Then

```math
 \frac{\alpha L}{W}
 \le 2^j+\frac{2^k-2^j}{\lfloor H/4\rfloor}
 =O(2^j+FP/\ell),\qquad
 H=\left\lfloor\frac{\ell}{2^{20}F}\right\rfloor .
 \qquad (6)
```

In particular bounded menus give no unbounded factor over $`P/\ell`$ at $`2^j=O(P/\ell)`$. For a target $`P/\ell^\beta`$ with $`0\le\beta\lt1`$ and $`2^j=o(P/\ell^\beta)`$, even $`F=o(\ell^{1-\beta})`$ fails. The circuit depends on the menu. A method choosing an unrestricted new map for each circuit escapes this conclusion.

## Construction and payment

For each block form a set of physical ports consisting of **all** ports reading one of its variables. Call this set $A$. Every such set has at least $\ell$ ports eventually. Otherwise the number $n$ of different variables at these ports is less than $\ell$. Fix every other block at top. On these $n$ variables no projected positive is coordinatewise below any projected negative. Otherwise the wire images would be comparable in the forbidden direction, impossible for the two closures. OR together the monotone conjunctions of high coordinates for the at most $`2^n`$ projected positives. This separates the original block for at most $`(n+1)2^n\lt P^8`$ binary gates, a contradiction. The same argument applies with a block hardness threshold at least a fixed positive constant times $`P^2`$.

Within each product the sets are disjoint. Hence there are at most $`M\le FP/\ell`$ sets counting multiplicities, with total multiplicity of ports at most $FP$. Form the increasing bits $`c_A(z)=\bigwedge_{i\in A}z_i`$ for at most $FP$ physical binary gates. Use the [reviewed 32-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) and the [same rank selector](prefix.md), now for

```math
 r'(z)=r(z)+H\sum_A c_A(z),\qquad D'=D+HM .
```

One implementation adds $H$ one-coordinate local lists per set. Each permits zero always and one exactly on $`c_A`$. Their new coordinates are private, impose **no** equations on the old coordinates and have no effect on affine feasibility. They are internal to the decision circuit. No ports, physical graph vertices, new observations or extra reports are supplied. These lists add precisely the displayed rank. They number $`HM\le P/2^{20}`$, so there are still $O(P)$ lists of bounded dimension. No complements are needed to form them.

For clarity, the [width-four recursion](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem) can simply include this offset in every rank threshold while leaving it fixed through the recursive restrictions. Emptiness is tested on the original lists. A true missing-sign test leaves the restricted list unchanged. For a false one the intersection empties the list or strictly lowers its dimension, hence also the adjusted rank. The false instance stays false by inclusion. On the short interval the original induction therefore applies. At width zero test nonemptiness and the adjusted lower endpoint. All calls use the start selected on the original input. Count the repeated unary offset by the same quadratic threshold tables. The offset conjunctions are shared. The four-level cost remains $`O(P^6)`$ including $O(P)$ children per positive-width call and the final decision. With $`D/P\le9/160000`$,

```math
 D'+1\le (9/160000+2^{-20})P+1\le 4P/2^{16}
```

eventually. Choose $`k=\lceil\log_2\lceil(D'+1)/4\rceil\rceil`$. Split intervals in order and pad at the right, giving the actual NOT inputs $`p(z)=\lfloor r'(z)/4\rfloor`$ in binary. As before, only one NOT per level is used, with successive dependence.

## Why every strict change now costs rank

Inside a chosen product a fresh block starts with **every** port of its set $A$ high. When the physical word changes, some port in this set goes low. Thus $`c_A`$ decreases by one. Every other term, even one from a different product, can only stay fixed or decrease. Any strict transcript decrease requires a physical change and therefore costs at least $H$ adjusted rank units. The spacing in word values is at least $`\lfloor H/4\rfloor`$. The bucket argument (2) in [the obstruction](prefix.md) proves (6). No step uses an average over products.

This remains true for new groupings in which a fresh step changes only previously untouched whole blocks of one menu entry. It can fail for repeated moves inside an already changed block. An equivalent sufficient input to this construction is any family of at most $M$ port sets, with an affordable total conjunction cost, such that each allowed physical change takes one entire set from all high to partly low. Repeated labels are paid as specified.

## Other widths on the same graph

The obstruction for minima and the consecutive walk in [the second note](switch.md) also apply to any fixed width $`w\ge3`$ with the full ordered selector $`\lfloor r/w\rfloor`$. For the first result replace the rounding denominator by $w$. For the second use rank $`w(2^{k-1}-1)+2`$, lose two on a negative and $w$ on a positive. Use $w$ edge pairs instead of four in the total installation. All required reserves remain linear or smaller with constants depending on $w$.

In particular, **conditional on** [WINDOW's width-seven construction](../l3-window/proof.md) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`, the same menu argument works at **seventeen** saved NOTs. Use its 64-cycle grouping and append the private one-coordinate lists. The window argument permits arbitrary fixed affine equations and counts all coordinates, including those absent from the equations. The new dimension bound is still constant per group, and

```math
 D'+1\le (1/19200+2^{-20})P\lt 7P/2^{17}.
```

The cost for $g=6$ stays $`O(P^6)`$ plus the shared conjunctions, within $`P^8`$ eventually. Use $`\lfloor H/7\rfloor`$ in (6). This is an application of a candidate theorem. The width-four result needs no such premise.

The added terms depend on the supplied products and can be discarded by a redesign. A lower-bound proof can exploit knowledge of that redesign or start by assuming an unbounded saving. This is an obstruction only to certificates that demand high scores on the supplied menu across **all** capped implementations. It does not impose a cost on arbitrary implementations for retaining optional bits.

## Finite controls

Run `python3 -B menu.py` here. It checks both slack inequalities with rational arithmetic and 1,915,200 fresh changes of a six-bit word with overlapping sets of ports. It also compares a two-coordinate equality test with its guarded restrictions in 20,400 cases through width four, keeping one offset through every child. These are local checks. The recursion at scale, expense of all lists and physical selector are hand arguments.
