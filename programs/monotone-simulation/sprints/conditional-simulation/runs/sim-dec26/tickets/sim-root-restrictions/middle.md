# A native middle interval already tests all small sources

Use the [same gate and length conventions](restrictions.md). For a target on $M$ bits, a **middle circuit of width** $d$ means one AND/OR circuit agreeing on every input of weight in

```math
[\lfloor M/2\rfloor,\ \lfloor M/2\rfloor+d).
```

Take $d$ integral, staying within the cube. No demand outside the interval. There is no supplied circuit on a different target with extra coordinates.

## Three equivalent tests under the ordinary K3 premise

* **K3.** For every sufficiently large $n$ the fixed $`F_n`$ has a middle circuit of size $`n^{O(1)}`$ at some $`d_F(n)\to\infty`$.
* **Graph.** The same for $`H_W`$ at its native triangular length $`M=\binom W2`$, for all large $W$, at some $`d_H(W)\to\infty`$ with one degree in $M$.
* **General.** For some $`d(B)\to\infty`$ and one polynomial in $B+s$, every increasing $B$-bit function with an ordinary circuit of size $s$ has a positive circuit on each interval of at most $d(B)$ consecutive weights, priced by that polynomial. The circuit may depend on the interval. Every ignored-coordinate extension is included.

The two fixed-family tests imply the general one **without** an ordinary-size premise. The general one supplies both fixed-family tests under $`C(F_n)\le n^A`$ eventually, by [ordinary closure](restrictions.md). No claim here converts an arbitrary saving in NOTs back into an interval guarantee.

## From K3 to every interval of a native graph

Take $`n=8v^2`$, $`N=\binom v2=Q`$. Force the first tree all high and the second all low. There are $b$ ones outside the graph before using the ignored bits. For a desired start $`0\le r\le N`$ set exactly $`\lfloor n/2\rfloor-b-r`$ ignored bits high. This fits since $`b+N\le2Q\le n/8`$ and $`n-2b-Q\ge13n/16`$. Every graph word of weight $u$ now has global weight $`\lfloor n/2\rfloor+u-r`$. Restriction of the **one** K3 middle circuit supplies the full interval starting at $r$ of width $`d_F(8v^2)`$, truncated at the top of the graph cube. In particular this supplies the native middle interval after truncation.

## Weight shifts inside native HALF-CLIQUE

We need the following freedom even though all graph edges are relevant. Write $`N=\binom v2`$ and take **any** $`W\ge4v`$, $`v\ge3`$. Set

```math
k=\lceil v/2\rceil,\quad K=\lceil W/2\rceil,\quad
a=K-k,\quad b'=W-v-a,\quad M=\binom W2,\quad t=\lfloor M/2\rfloor .
```

Keep the old $v$ vertices and all their edge bits. Make $a$ additional vertices a clique joined to the old vertices. The $b'$ remaining vertices are independent and have no edges to the old vertices. Edges from these vertices to the new clique can be set **arbitrarily**. A clique containing any of the $b'$ vertices has size at most $`a+1\lt K`$. A clique confined to the other vertices reaches $K$ exactly when the old graph has a $k$-clique.

The forced weight outside the old graph ranges over every integer from $E$ to $`E+ab'`$, where $`E=\binom a2+av`$. In fact

```math
E+N=\binom{a+v}2\le t,\qquad
E+ab'=M-\binom{W-a}2\ge t .
```

Both $a+v$ and $W-a$ are at most $`5W/8+1/2\le2W/3`$. For either integer $x$ this gives $`\binom x2\le \tfrac49\binom W2`$ (compare both factors), proving the bounds with the floors. For any old start $`r\in[0,N]`$ choose exactly $`t-E-r`$ of the optional edges. Now **every** old graph of weight $u$ has weight $t+u-r$ on the larger graph. The larger native middle circuit restricts to a positive circuit on the old interval starting at $r$, of the same width up to truncation.

## Why arbitrary small sources fit

Take any increasing $B$-bit $f$ of ordinary size $s$. Apply the [one-edge construction](restrictions.md#a-separate-restriction-for-every-small-tree) with $`V(y)=f(y)`$. The witness equivalence follows from monotonicity and the choice $y=x$. This is a restriction of $`H_v`$ for $`v=O(B+s+1)`$ with $`v\ge B`$ by the input parts. In particular, for one constant $e$ the graph has exactly $`e+|x|`$ edges present on **all** inputs. Even an ignored bit occupies a distinct edge. General projections repeating variables would lose this identity.

Choose $W=4v$. For any input interval starting at $l$, apply the shift just proved at old graph start $`r=e+l\le N`$. Composing the two restrictions sends input weight $u$ to $`t+u-l`$ and retains the target bit. A middle circuit of size $`M^P`$ costs at most $`O_P((B+s+1)^{2P})`$. For all large $B$ a common width is

```math
d(B)=\min\bigl(B,\ \min_{W\ge4B} d_H(W)\bigr).
```

This diverges even without monotonicity of the width schedule. Finite exceptions can use positive truth tables. The entire argument uses a nonuniform restriction at each length. Applying it to each weight separately also recovers an ordinary polynomial circuit for any polynomial-size witness description of the displayed form in [the local proof](restrictions.md), by adjoining the exact-weight masks. There is no assumption here that an arbitrary witness can be found by a circuit.

**Logarithmic scale.** If the graph test gives $`d_H(W)\ge\alpha\log M`$ for some fixed $`\alpha\gt0`$, choose $`W\ge4v`$ also at least $`B^{1+C/\alpha}`$, rounded up, for any fixed $`C\gt0`$. Then the transferred width covers $`C\log B`$ at polynomial cost in $B+s$, with degree allowed to depend on $C$. K3 gives the same implication by the first shift. Restoring zero below and one above a requested interval takes only two positive threshold masks. This connects the fixed families to [Fathi's middle-layer question, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) with the [earlier coefficient convention](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md). Divergence alone provides no positive logarithmic coefficient.

**Decision.** Ignored-input padding for ordinary size is free. For a growing positive band there is an additional existence question, even on the native graph itself. Restricting this particular middle-band test to K3 or HALF-CLIQUE does not weaken the general problem under the small-source assumption. The [exact circuit comparison](transfer.md) leaves open gains from graph circuits whose shared information varies within one weight.
