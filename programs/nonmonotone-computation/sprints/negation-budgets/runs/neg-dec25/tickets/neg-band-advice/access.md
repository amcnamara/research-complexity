# What the compiler can learn from the supplied gates

The menu price in [the product bound](product.md) allows an arbitrary summary of the entire description. A count of individual bits read can be much higher. Here is a tight polynomial-feasibility criterion for reading the description of the same type of address test.

## The access model

Use $K$ addresses with the **same** public cutoff $`B=\lceil\log_2 n\rceil`$, independent of the requested width. The input length is $`N=n+2\lceil\log_2 K\rceil`$. Each $`X_i`$ has size $a=n/2$ and is represented by $n$ individual membership bits. Make all other syntax fixed by computing the containment test as

```math
\bigwedge_{j=1}^n (b_{ij}\lor z_j),\qquad b_{ij}=[j\notin X_i].
```

Use the common guard on the whole supplied circuit. The $Kn$ constants are the only variable fields. A read reveals one of them.

Before the data arrive, allow a polynomial-size menu of preprocessors with arbitrary selection from the description, meaning $`O(\log n)`$ bits of unrestricted advice. The selected preprocessor can adaptively read the individual constants, interleaved with polynomially many signed calls on arbitrary chosen rails. It may compute without a time bound and produce arbitrary monotone wiring with polynomially many further full calls. No further access to the payload is allowed during data evaluation. All guarantees here are deterministic, exact and worst-case. Let $K$ be polynomially bounded.

**Criterion.** For $D$ central layers starting at $N/2$, put $`\ell=\min(D-1,B)`$ and assume $`\ell\ge1`$. A budget of at most $`K(n-m)`$ distinct reads overall, for an integer $`0\le m\le n`$, suffices at polynomial call cost if and only if

```math
\ell\log_2(1+m/\ell)=O(\log n). \qquad (4)
```

The upper construction uses polynomially many binary AND and OR gates. The lower bound gives all intervening monotone gates for free. The budget need not be distributed evenly. When $`D\to\infty`$, (4) forces $`m=n^{o(1)}`$ for positive $m$. When $`D-1\ge B`$, exactly $`m=O(\log n)`$ is feasible in asymptotic order. Bounded widths allow all bits unread. For a single layer the usual threshold substitution suffices without reading a bit.

## Upper construction

Read the same $n-m$ positions at each address. The number $t$ of hidden ones among the remaining $m$ positions is known by subtraction. Include the public upper threshold separately. For the remaining case at a valid selector, require the known hidden ones to be present. The free data then have weight at most $`t+\ell`$ on the relevant inputs. The oracle can be restricted to this address and the known positions set to their hidden values.

If $`m\lt4\ell`$, enumerate all $t$-sets of free positions. For each, test containment and the answer on its exact completion with the known bits. That completion has weight $a$, so it answers one precisely for the true hidden set. There are at most $`2^{4\ell}`$ trials. If $`m\ge4\ell`$, use the [decoder](decoder.md) in dimension $m$ with surplus $`\ell`$, replacing the required starting weight by $t$. Its proof uses only the known total, the upper bound on excess and the partition parameters, so $t$ can range from zero to $m$. Try all $`2^{O(\ell\log(m/\ell))}`$ messages of that total, using the soundness for wrong messages. A guarded positive answer gives a subset of the original input on that address. At the true hidden set the correct message gives acceptance, retained at supersets by monotonicity. Condition (4) makes either construction polynomial, even with separate copies for all addresses. This argument is nonuniform as in the partition construction.

## Lower bound with adaptive reads

Suppose (4) fails. Pass to a subsequence where its left side divided by $`\log_2 n`$ tends to infinity. Then $`m/B\to\infty`$ and

```math
\ell\log_2(m/B)=\omega(\log n).
```

Indeed $`\ell\log_2(1+m/\ell)=O(m)`$, replacing $1+m/\ell$ by $m/\ell$ costs at most $`\ell`$ eventually, and $`\ell\log_2(B/\ell)=O(B)`$.

Choose all the hidden sets uniformly and independently. Fix a menu entry and a particular address $i$, then fix all sets at other addresses arbitrarily. We upper bound the mass of instances on which this preprocessor succeeds everywhere while reading at most $n-m$ constants at $i$. Let $q$ bound all its calls, both before and after data arrive. Cap its behavior on irrelevant histories as well, since only successful computations within budget matter.

### Removing prior evaluations without conditioning on their misses

Run preprocessing with the true answers to individual reads but the **baseline** $`[|Z|\ge a+B+1]`$ in place of the payload at $i$ for full calls. Stop before a distinct read beyond $n-m$ at this address. Pad the read transcript with unused positions to exactly $n-m$ distinct reads if needed. Use any fixed order for padding. These choices depend only on previously observed constants and the fixed other addresses. Conditional on this padded transcript, the unknown set on the remaining coordinates is a uniform $t$-subset. Equivalently the observed bits have the law of sampling without replacement, even when their positions are chosen adaptively.

Except with probability $`2^{-\Omega(m)}`$, $`m/4\le t\le3m/4`$. For example, the distribution of the remaining count equals that in a fixed block of $m$ fair bits conditioned on exactly $n/2$ ones overall. That conditioning costs a factor at most $n+1$. For the lower tail, the expectation of $`3^{-t}`$ before conditioning is $`(2/3)^m`$, so its probability is at most $`(2\cdot3^{-3/4})^m`$. Use symmetry for the upper tail and $`m\gg\log n`$.

On such a transcript set $`A=\binom m t`$ and $`M=\binom{t+B}t`$. A first differing offline answer must use an exact query at $i$, contain all the known hidden ones and contain the hidden free set in at most $t+B$ free positions. The fraction of exceptional completions is at most $`qM/A`$ by union over the fixed baseline run. This is $`2^{-\Omega(m)}`$, since $`\log_2 M\le B\log_2(e(1+m/B))=o(m)`$ and $`A\ge(m/t)^t`$ is exponential in $m$. No conditioning on absence of previous hits is needed. If the baseline stops for exceeding the read budget, only exceptional completions could have succeeded within that budget.

### One fixed residual wiring

For the rest of the completions the produced wiring is fixed. Freeze the read data positions to their hidden values and the selector to $i$. The lower and upper inputs used below have free weights $t$ and $`t+\ell`$, giving total weights $`N/2`$ and $`N/2+\ell`$. This restriction is for testing only. The wiring may query any address and set any rails, including at frozen positions.

Let $G$ be the set of successful free completions for this wiring. If the online baseline at $i$ accepts some such upper input, at most $qM$ completions can see a first reply change there. At most $M$ more would have to accept because their hidden set is contained in the input. Thus $`|G|\le(q+1)M`$.

Otherwise compare acceptance at each completion in $G$ on its own lower input with baseline rejection at every extending upper input. The [first-drop argument](../neg-band/barrier.md) needs a common exact query containing the hidden free set, with at most $B$ additional free coordinates. Let $`u=\lceil\ell/2\rceil`$. Conditional on a given lower endpoint the fraction of uniform upper extensions meeting at least $u$ such additional coordinates at any possible site is at most

```math
q\binom B u\left(\frac{\ell}{m-t}\right)^u
\le q(8eB/m)^u=o(1).
```

For smaller intersections, each baseline query at a fixed upper endpoint accounts for at most $`\binom{t+u-1}t`$ of its $`\binom{t+\ell}t`$ lower neighbors. Counting uniform incidences as in (2) gives

```math
\frac{|G|}{A}\le
2q\frac{\binom{t+u-1}t}{\binom{t+\ell}t}
\le 2q(4\ell/m)^{\ell-u+1}
=n^{-\omega(1)}.
```

Both estimates use $`\ell\log_2(m/B)=\omega(\log n)`$. The exceptional cases also have superpolynomially small mass. Average over transcripts and the fixed other addresses, then union over the polynomially many menu entries and addresses. Any computation within the total read budget leaves at least one address with at least $m$ unread bits. A successful simulation everywhere would require the union to have probability one. This proves necessity.

## What access invalidates this bound?

These are three distinct operations on the same guarded family.

* **Arbitrary summary before seeing the input.** At logarithmic width the [decoder](decoder.md) takes $`O(K\log^2 n)`$ summary bits and one call. Charging only those bits ignores the work of discovering them. In contrast (4) forces at least $`K(n-O(\log n))`$ individual reads when only logarithmically many additional summary bits are free.
* **Static internal information.** If the behavior of all exposed gates on every possible query is determined by $r$ additional data-independent bits, those bits can be part of the menu index. Once fixed, the exposed signals are known monotone maps of the signed wires and can be substituted for free in the lower-bound model. This charges their joint description, even when the maps are used repeatedly.
* **A live interior wire.** In the explicit syntax above, expose just the pre-guard payload value during a call. Its gate is at a fixed public location. This payload uses only positive data wires and constants. Feed the original data and selector on the positive rails and ignore the negative rails. The exposed value already computes the total target, with one common wiring and no hidden constants read offline. A wire carrying one bit per input can represent many functions of the input. Counting it as one bit of static advice would give a false conclusion.

None of these lower bounds applies to arbitrary inspection and redesign at no charge.
