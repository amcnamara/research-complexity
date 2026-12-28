# Reassembling the whole host

Use [the same parameters and costs](result.md#common-instance-and-costs). With $`N=P+2-w`$ full window starts and $`q=\lceil w/c\rceil=\Theta(g)`$, the converse price on $H$ is

```math
 D_H\le k+K P^2+\min\{N M_H(w),\ q U_H(w)\}.
```

Here $K$ depends only on the fixed degree and scale bounds. The two options differ in whether the monotone circuits for different windows share an implementation. We require only the original partial answers on each window. No consistency across gap inputs is needed.

## Exact producers

Propagate the local success flags of $T$ backwards through enabled pairs for $`2|E(H)|`$ rounds. A shortest successful walk need never repeat an arrival state. Each state costs a bounded number of binary gates per round. AND the final flags with the enabled start tests. Use prefix thresholds to count these bits, the raw bits and the score. Each prefix threshold is the OR of its preceding value and the AND of the new bit with the preceding threshold one lower. For $S$ append $c$ wires for each of the first $`W_0`$ thresholds of $T$ to the raw bits, using zero beyond the possible count. There are $`O(P)`$ entries in each list. The total cost so far is $`O(P^2)`$.

Use [shared binary search](https://github.com/amcnamara/research-complexity/blob/8a17fe959c6f8cf832384ddae398d45ac0ae9cda/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/selector.md#realizing-the-actual-not-input-vector) on $`[0,r)`$ with root flag one. On each level OR the parent flags ANDed with their midpoint threshold $`[S\ge jw]`$, where $j$ starts the right half. Use exactly one NOT on this OR. For each parent, AND its flag with this NOT output for the left child and with the NOT input for the right. At every level exactly one parent is live, so the actual NOT inputs spell $J$ on every word. This costs at most $4(r-1)$ binary gates and $k$ unary gates. Denote the final one-hot flags by $`f_j`$.

## Guards and endpoints

Put $`x=|Z|`$. For every $`0\le j\lt r`$ and integer $`0\le t\le W_0`$ use

```math
 h_{jt}=f_j\ \wedge\ [T\ge t]\ \wedge\ [x\ge jw-ct],\qquad
 a_{jt}=\min\{P+1-w,\max\{0,jw-ct\}\}.
```

Thresholds outside the feasible range are constants. The last guard prevents using a circuit below its window. To check it, the actual $`j=J(Z)`$ and $`t=m(Z)`$ always give a live term. Conversely every live term has this same $j$ and $`t\le m(Z)`$, hence

```math
 jw\le x+ct\le x+cm(Z)\lt jw+w .
```

Thus $x$ lies in the interval starting at $jw-ct$ of width $w$. Moving a negative start up to zero keeps $x$ inside, as does moving an excessive start down to $P+1-w$ since $`x\le P`$. An interval missing the entire weight range has no live term. This covers the first and last bins and any unused ranks.

**Independent windows.** Group the live flags by $`a_{jt}`$ using ORs. AND each group with one copy of its corresponding monotone decision and OR the results. There is at least one active decision. All active decisions are correct on either sign. This costs at most $`NM_H(w)`$ for the decisions, with $`O(r(W_0+1)+P)`$ extra binary gates.

**One programmable window.** For every live $t$, the displayed inequalities give $`c(m(Z)-t)\lt w`$, so $`m(Z)-q\lt t\le m(Z)`$. Only one live guess is possible in each residue class modulo $q$. For each class separately, form a vector by ORing its flags by start, and also the OR of all its flags. When nonempty, this vector is one-hot and names a valid window. Feed it and $Z$ to a copy of the circuit of price $`U_H(w)`$. AND the answer with the nonempty flag to suppress arbitrary behavior at an all-zero vector. OR over classes. Each original flag feeds two groupings. Use the free constant zero for an empty group. Thus $q$ copies suffice with $`O(r(W_0+1)+q)`$ extra binary gates, including output selection. No guess uses a new complement.

There is a further consequence of the [joint extraction](result.md#aligning-the-endpoints) on the induced graph $F$. For ordinary weights alone use $`\ell=\lceil\log_2\lceil(p+1)/w\rceil\rceil\le k`$ NOTs to select $`\lfloor |Z|/w\rfloor`$ on the retained input $Z$ by the same search. Round the last start down if necessary and OR the flags by adjusted start to give a one-hot vector. **One** copy suffices. Hence the unrestricted minimum $`C_\ell(F)`$ is at most $`D_H-k+\ell+O(P^2)`$. This uses the original $w$ and the adjusted charge on $F$.

## Price at the common cap

* If $`D_H\le P^8`$, then $`M_F(w)\le P^8-k`$ and $`U_F(w)\le P^8-k+O(P)`$. A single window costing more than $`P^8-k`$ on the specified $F$ rules this rank out. The comparison uses **original** $P$. The induced length satisfies $`P^8=(1+O(1/g))p^8`$, so a lower bound barely above $`p^8`$ need not suffice.
* Conversely $`M_H(w)\le P^7`$ suffices for $`D_H\le P^8`$ eventually, since $`(w-2)P^7`$ absorbs $`KP^2+k`$. So does $`U_H(w)\le(P^8-k-KP^2)/q`$. In particular excluding this rank at the cap requires some whole-host window costing more than $`P^7`$ and joint cost above the latter threshold. The forward restriction alone gives no extension back to $H$.
* On the [fixed central family](https://github.com/amcnamara/research-complexity/blob/8a17fe959c6f8cf832384ddae398d45ac0ae9cda/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) keep the first valid labelled tuple and tree construction, charged only at its first core vertex, before all budgets. The comparison works for every choice satisfying the same construction bounds. Under [the checked premises](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) of simultaneous induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree, $`P=16v`$ and $`\log_2(2C_k(H)+1)=\Omega(\log_2 v+v/2^k)`$. The unrestricted minimum $`C_k(H)\le D_H`$ allows arbitrary producers and at most $k$ NOTs. At the present scale the converse then gives $`M_H(w)\ge 2^{\Omega(g^2)}`$ on this family, since losing a factor $N$ costs only $`O(g)`$ in the logarithm. This leaves the checked bound unchanged. There is no assumption that $F$ belongs to that family.

## Why arbitrary producers remain open

The forward argument uses a fixed input rank on each padded window. Even a cheap alternative rank can destroy that property. Take $`u=\lceil(P+1)/r\rceil`$ and use the same search for $`\lfloor |Z|/u\rfloor`$. In the equal-group setting $`W_0=\Theta(v/g)`$, so $`w\gt u`$ eventually. Under any fixed exterior padding and the zero-crossing substitution the raw weight is a constant plus the internal weight. No full $w$-window fits one rank.

This also obstructs a single comparison which forces rejection below its cut and acceptance above. On $F$ take a positive of weight $`a=|V(F)|`$ and a negative of weight $a+w-1$. For the latter use constant tables satisfying every vertex except a root, by processing a spanning tree to that root. The column has weight at least $`p-2^\Delta`$, sufficient since $`p\ge 2a`$ and $`w=o(a)`$. Delete to the desired weight. Under the common padding the negative rank strictly exceeds the positive rank. No cut can lie weakly above the former and weakly below the latter.

This is a counterexample to a proposed **extraction step**. The inexpensive producers have no demonstrated inexpensive full continuation. A general-host lower bound still needs a cost argument for arbitrary actual producers or a different extraction, as well as sufficient window hardness wherever it is invoked.
