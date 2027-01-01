# A quartic scalar cover under arbitrary contamination

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author strengthening of [the open region](open.md). The model and the order of quantifiers are those of [the collective profile](profile.md). Use the same $`k=3r`$, partition into $H$ and $E$, baseline $P$, $l$, $N$, $p$, $b$, $`\beta`$ and notation for normalized demands as in the open region. Thus

```math
 l=\lceil20r^{2/3}\rceil,\quad |H|=\lfloor4(r-l)/3\rfloor,\quad
 N=|E|,\quad p=l/N,\quad b=p(l-1)/(N-1),\quad \beta=(r-l)/|H|.
```

At all sufficiently large dimensions allow every required input whose pair readings are induced by

```math
       (1-\delta)P+\delta Q,\qquad 0\le\delta\le1/(100k),             \qquad (1)
```

where $P$ uses independent uniform layers of sizes $`r-l`$ in $H$ and $l$ in $E$, and $Q$ is **any** law on the $r$-sets. For each fixed $H$ one collectively sound cover accepts all of (1) at zero allowance, as well as zero. It uses $`O(k^4)`$ systems and only the monomial **one**, also next to each cap. Every nonzero grid point in (1) still costs $`\exp(\Omega(r^{1/3}\log r))`$ under individual soundness. Even across permutations there is a polynomial cost to selecting and evaluating this particular family at grid endpoints.

## Tests and their margins

Check nonnegative pair inputs. At positive mass normalize by that mass and write $u$ for singleton readings and $Y$ for pair readings with diagonal $u$. As in [the scalar calculation](open.md#collective-tests), a mandatory set $U$, optional set $D$ and cap $s$ give

```math
    c=F_U\ge0,\qquad
    \sum_{j\in D}d_j^+\le sc,\qquad
    d_j^+=\max\left(0,u_j-\sum_{i\in U}Y_{ij}\right).                 \qquad (2)
```

At zero allowance these are exact scalar tests. Sufficiency uses the chosen mass $c$, those nonnegative singleton moments on $D$ and zero elsewhere after restoring the original scale. The box follows from the [grid scaling bounds](../tp-escape-plane/plane.md#one-test-on-a-mandatory-set-and-an-optional-set), including on arbitrary nonnegative inputs. All pair upper bounds hold. At zero mass take zero moments. Use one full interval with cap $r$ for literal coverage. We describe the additional systems.

**Two or more high labels.** For every mandatory pair from $H$ use *all* remaining labels as optional, at cap one. On $P$ demands in $E$ are $`p(1-2\beta)\le-p/2`$. In the remaining high labels they are

```math
          \beta\left(1-2\frac{r-l-1}{|H|-1}\right)\le-\beta/3
```

eventually. The change in either is at most $`3\delta`$. Thus all demands stay negative, and the mandatory loss is nonnegative for genuine inputs. At an arbitrary admitted array every extension of this pair has nonnegative loss by (2) and nonnegative pair costs. This eliminates the high-label cutoff based on degree-two moments.

**Totals.** Retain the empty and singleton mandatory tests for totals from [the open region](open.md#collective-tests). They force

```math
 l-1\le u(E)\le l+1,\qquad
 0\le 1-u_i,\qquad \sum_{j\in E}(u_j-Y_{ij})\ge(l-1)(1-u_i)            \qquad (3)
```

for every $i$. Indeed, use the two complementary unconditional caps, then for each singleton use cap $`r-l+1`$ on the other labels of $H$ and subtract from the full signed demand sum $`r(1-u_i)`$. At (1), $`k\delta\le1/100`$ handles the unconditional change. The baseline conditional surplus before dividing by the miss probability is at least $`1/8`$, so $`(1-\delta)/8-k\delta\gt0`$ handles the singleton tests too.

For every $`i\in H`$, let $`m_1=\lceil1/(3p)\rceil`$ and use the complementary cap $`r-1`$ to impose $`u_i+u(A)\ge1`$ for every cyclic window $A$ of length $`m_1`$ in $E$. The baseline has sum at least $`3/4+1/3`$, and multiplication by $`1-\delta`$ leaves at least one. Averaging gives

```math
                0\le1-u_i\le m_1(l+1)/N\le0.35 .                     \qquad (4)
```

**Small data sets.** Set $`m=\lfloor1/p-p\rfloor`$. Use empty mandatory set with every data triple $T$, and each high singleton mandatory set with every single data label as $T$. With $`h=|T|`$, join $T$ to each cyclic window of length $`m-h`$ among the other data labels, at cap one. On the baseline every such system has slack $`c(1-mp)\ge p^2/8`$. Changes under (1) have magnitude at most $`(2m+1)\delta\lt p^2/8`$, using $`kp^3\ge lp^2\ge8000/9`$. All rotations use fixed label orders.

For these mandatory sets the positive demands on $E$ sum to at least $`(l-1)c`$ by (3). With $`\alpha=(m-h)/(N-h)`$, averaging (2) yields

```math
 \sum_{j\in T}d_j^+
   \le c\,\frac{1-\alpha(l-1)}{1-\alpha}
   \le c\,\frac{(1+p+h)l+m}{N-m}
   \le (h+1.05)cp .                                                    \qquad (5)
```

Here $`m\ge1/p-p-1`$, $`m/l=o(1)`$ and $`m/N=o(1)`$. For no high label, (5) gives $`u_i+u_j\le4.05p`$ on every data pair and $`u(W)\le1.35p|W|`$ on every data set of size at least three by averaging its triples. For one mandatory high label we have $`d_j^+\le2.05cp`$ individually.

**Data pairs.** Write $`F=1-2p+b`$, $`a=p-2b`$. For each mandatory data pair take all cyclic windows on the remaining data, now with

```math
             s=\lceil200/p\rceil,\qquad d=\lfloor sF/a\rfloor-1
```

as cap and window length. Thus $`d\sim200/p^2=o(N)`$. Baseline demands equal $a$ and $`sF-da\ge a\sim p`$. Under (1) the change in (2) is bounded by

```math
       3(s+d)\delta\le (6+o(1))/(kp^2)\lt p/10
```

eventually. This use of shorter windows protects the margin under the larger perturbation.

On any admitted point use $`x=d/(s(N-2))`$, $`x_*=F/(a(N-2))`$. The [pair calculation with the imprecise totals](open.md#collective-tests) used only (2) and (3) to give

```math
      Y_{ij}\ge\frac{lx-1}{1-2x}(1-u_i-u_j)-\frac{3x}{1-2x} .         \qquad (6)
```

In detail, before averaging, the signed demands on all other data sum to at least $`l(1-u_i-u_j)-3+2Y_{ij}`$, by adding the two singleton estimates in (3), subtracting $`u(E)`$ and restoring $`2Y_{ij}`$. Multiply by $x$ and upper bound by $`1-u_i-u_j+Y_{ij}`$. Both $x$ and $`x_*`$ are asymptotic to $`1/l`$. The [rounding identity](pairs.md#lower-bounds-on-every-pair) gives

```math
 0\le\frac b{1-2p}-\frac{lx-1}{1-2x}
   =\frac{(l-2)(x_*-x)}{(1-2x_*)(1-2x)}
   \le(2+o(1))p/s\le0.011p^2
```

eventually. This uses $`x_*-x\lt2/(s(N-2))`$. Since $`b\sim p^2`$, $`u_i+u_j\le4.05p`$ and $`3x/(1-2x)\le6/l\le(54/8000)p^2`$, (6) gives $`Y_{ij}\ge0.96p^2`$.

## Every word and every permutation

The only outstanding signs are in mode $`(0,1)`$ with at most one high label. For the data subset $W$ put $`t=p|W|`$. With no high label, use $`1-4.05p`$ for sets smaller than three and otherwise

```math
 F_W\ge1-1.35t+0.48(t^2-pt)\ge1-1.36t+0.48t^2\gt0 .
```

With one high label $i$ use (4), (5) and $`t^2-pt\ge0`$ to get

```math
 F_{\{i\}\cup W}\ge c-2.05ct+0.48(t^2-pt)
     \ge c(1-2.1t+1.3t^2)\ge0 .
```

Indeed $`1.3c\le0.455`$ and $`1.3p\lt0.05`$ eventually. Both final quadratics have negative discriminant. This includes $`c=0`$ and empty $W$.

There are at most $`N\binom N3`$ unconditional triple systems. All other groups together have $`O(k^3)`$ systems. These are separate moment tests with only the constant square base. Finitely many smaller dimensions may use every word as a mandatory set with no optional labels, and the full scalar interval.

Listing all choices of $H$ would give $`\binom k{|H|}`$ covers. For this family on the signed grid the cost of using them has a smaller direct bound. Reject negative entries and accept zero. Otherwise recover a candidate $H$ by the comparisons $`u_i\ge1/2`$. Reject if its cardinality is wrong. Take the labels in each part in increasing order, and evaluate the fixed cover above for that partition. On (1) these comparisons always recover the intended set, since $`\beta\ge3/4`$ and $`p=o(1)`$. On any accepted array the selected tests are collectively sound, regardless of how that set arose.

This selection and evaluation costs polynomially many Boolean gates in the original grid length. Order the labels by summing prior membership bits and selecting by rank. At those positions all tests have fixed indices. Each (2) uses signed sums, positive parts, multiplication by an integer cap at most $k$ and comparisons. Clear the common scale and the denominators with $`r(r-1)`$ on the original integer readings, without ever dividing by mass. Each integer has the field width plus $`O(\log k)`$ bits. Even computing every sum separately uses a polynomial number of elementary binary additions and comparisons. By the [endpoint linkage](../tp-escape-plane/plane.md#endpoint-linkage) the corresponding restricted separator has polynomial lift price, with no assumption about fractional evaluations. This branch by itself need not keep required points outside the promise. There is **no** inferred improvement to the full $B$ or $V$.

## Individual lower on the enlarged region

Use [the open-region sampling and completion](open.md#the-same-nonzero-points-are-expensive-locally) with the same constants. Only the change from the baseline needs a new estimate. For the interval found by sampling, $`h=|U|\le r^{1/3}/1000`$. Each normalized mandatory loss changes by at most $`(1+h+\binom h2)\delta=o(1)`$, and each summed demand changes by at most $`k(1+h)\delta=o(l)`$. Thus the same $`s\ge l/2`$ follows even with the small allowance. For $`h\le1`$, the miss probability is still above $`3/4`$, so the integral filler bound still holds directly on the perturbed law. All room and monomial counts are unchanged. This proves the asserted expense at **each** nonzero required grid point of (1).

The full-support examples already present at $`\delta=k^{-3}`$ remain in (1). At the new endpoint one may likewise take uniform $Q$ and clear by $`100k\binom{|H|}{r-l}\binom Nl\binom kr`$, inside the fields. Thus the separation includes laws with no forbidden masks and no compulsory labels.
