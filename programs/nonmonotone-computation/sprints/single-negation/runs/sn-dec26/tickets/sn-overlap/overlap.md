# How many supports need different answers?

The [cut argument](cut.md) gives a quantitative distinction between the support rule and a branch tag. Keep the same [source](source.md) and require $`J_L=f`$, but now allow arbitrary proof labels. For a redesigned producer write

* $g$ for the number of binary gates,
* $r$ for the **maximum** number of rectangles needed at one physical node,
* $h$ for the number of distinct supports of minimal true inputs with selector $`(1,0)`$ on which both an accepted and a rejected proof exist.

Let $`M=3^{n+1}g`$ and $`m=2t-1`$. The following comparison holds without imposing support consistency.

```math
 2r q^t+2^{t+1}h+q^t(1+\sqrt q)^t
 \ \ge\ \frac{q^{2t}}{2^{2m+1}M^2}. \qquad (1)
```

Here $h=0$ for any support-only rule. The producer has a binary gate since the output depends on several essential inputs. If $`M\gt q^t/2^{m+1}`$ the right hand side is less than two, so suppose otherwise. The projection argument gives $`|I|\ge 3t-\log_q M\ge 2t`$ and then $`|U|\ge q^m/M\ge 2\cdot2^m q^{t-1}`$. All these steps used only production of $B$. The [distance count](distance.md#distance-first) thus applies with $`|U|\ge 2a`$, so there is a fiber with at least

```math
 \frac{|U|^2}{2^{2m+1} q^{m-1}}\ge
 \frac{q^{2t}}{2^{2m+1} M^2}
```

ordered pairs differing everywhere. At least half of this lower bound minus half of $`q^t(1+\sqrt q)^t`$ have odd parity. These are precisely the true supports **as indexed by ordered pairs** in the selected square.

An accepted entry must be true on its support. So rectangles covering the accepted entries cover only odd pairs there. By orthogonality they cover at most $`r q^t`$ pairs in total. For a rejected odd pair, exactness supplies an accepted proof with the very same support by minimality. Such a support specifies the unordered pairs of symbols at all $t$ double positions. There are at most $`2^t`$ possible orders for them, and each order specifies both strings in the square. Thus at most $`2^t h`$ rejected odd pairs occur. Adding proves (1). [The formal counting lemma](Charge.lean) checks the assignment of direction bits and the cover bound.

## Consequences

Since $`2^{O(t)}=q^{o(t)}`$, (1) implies all three statements.

* With polynomial $g$, support consistency forces $`r\ge q^{(1-o(1))t}`$.
* With support consistency and polynomial $r$, one needs $`g\ge q^{(1/4-o(1))t}`$.
* With both $g$ and $r$ polynomial, $`h\ge q^{(2-o(1))t}`$. A single tag bit can suffice to decide membership, but the disagreement between proofs must affect at least this many different supports.

Every one of the counted supports is **nonminimal** for $B$. On selector zero a true support contains at least $t$ colliding positions. Retain occupancy and just one collision and $B$ is still true, with a strict deletion since $`t\ge2`$. Hence trying to assign answers only on the minimal inputs of $B$ misses the obstruction. The cuts of codeword proofs force these additional supports to occur in any small producer.

In particular with $h=0$ the **joint price** $`g+r`$ is at least $`q^{(1/4-o(1))t}`$. Indeed if $`r\ge q^{t/4}`$ this is immediate. Otherwise the left side of (1) is at most $`q^{(3/2+o(1))t}`$ and solving for $g$ gives the bound.

## Testing the redesigns

**Append the zero cofactor.** In general $`A\le B`$, so $`Q\lor A`$ computes $B$. Accept the original language on the old branch and all proofs on the new one. With a branch tag this realizes $f$ at a cost of at most $`b+s+1`$ gates and $`R+O(s+1)`$ rectangles using disjoint internal gates. The old contexts retain their covers, the new nodes use one rectangle each, and shared raw leaves have one row. In our example all selector-zero proofs on the old branch are rejected. At any minimal true selector-zero support arising there, the appended branch has an accepted proof of exactly that support. Equation (1) forces many such disagreements. With no cap on new covers the maximal rule accepting all true supports works, as in the [previous scope calculation](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/covers.md#scope-if-producers-may-be-optimized).

**Keep the unsimplified continuation.** The [general retention argument](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/result.md#why-simplification-of-the-one-cofactor-matters) still gives $`J_L=f`$ for the maximal support rule on $`H(x,1)`$. Here every splice of the original producer can still be completed by choosing the pinned one. At a minimal true selector-zero support, taking a proof of $F$ in place of that one also works with no new labels. Consistency forces the same answer at both completions. The forced matrix survives in the constant branch.

**Add a single AND.** Use $`Q\land Q`$ with both wires reading the same physical producer. On this specified $Q$ the maximal support rule again gives $`J_L=f`$. If selector one is available and $B$ holds, repeat a proof using it. Otherwise choose the $t$ pairs witnessing $F$. In the two invocations choose opposite members of each pair in the two proofs of $D$, and any available symbol elsewhere. In both invocations prove $C$ using one selected pair. Their union has a true support. Soundness follows by monotonicity. The [earlier example](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/covers.md#a-single-extra-paid-gate) admitted a cheap cover by comparing against a single forbidden row. Here (1) applies to this enlarged producer too. Repeating a wire can give the necessary supports while the price of labeling them remains large.

**Ordinary evaluation.** The maximal rule on a given support can be evaluated by the positive decision circuit in [the construction](source.md#physical-costs). Even an unfolded proof need supply only its union of labels. The lower bound concerns the number of rectangles needed for membership after splicing a row and a context, with arbitrary tests on the two sides. It gives no lower bound on ordinary evaluation or on unrestricted positive decision size.
