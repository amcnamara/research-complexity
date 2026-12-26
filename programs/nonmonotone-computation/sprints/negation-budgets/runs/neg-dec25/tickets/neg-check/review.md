# Independent check of the middle interval implication

**Confirmed under the stated assumptions.** This verdict concerns only [the historical comparison at 0973310e](https://github.com/amcnamara/research-complexity/blob/0973310e48aeda02d2b3d6c5df159930118f523f/metrics/2026-12-25-circuits/central-bands.md). The linked parent is `neg-band`. The verdict does not cover the parent's current work. The review record contains the statement-first freeze and file digest. I knew the general threshold and inversion ideas and had no prior exposure to the proof.

For each fixed $A$, assume one exponent $B=B(A)$ works at every length for every qualifying total monotone target. Each target gets one monotone circuit of size at most $`(4n)^B`$ correct simultaneously on weights $`2n,\ldots,2n+D-1`$, where $`1\le D=D(4n)\le n`$. The ordinary size cap is $`(4n)^A`$. Use exact nonuniform Boolean DAGs, binary AND and OR, free constants and wires, unlimited depth and fan-out, one output and every NOT charged. The conclusion uses the same basis. The width bound additionally assumes the hard family below.

## Can the endpoint cost another NOT?

Write $`w=|x|`$, $`K=\lceil n/D\rceil`$ and $`k=\lceil\log_2 K\rceil`$. Partitioning all $`n+1`$ weights naively loses a gate when $`n=D2^k`$. Reserve the **top** weight instead. For a monotone $n$-bit target $f$ of size at most $`n^A`$, ignore $`3n`$ extra inputs. This preserves its ordinary gate count. In copy $`H_j`$ of its single band simulator, tie $`2n-jD`$ extra inputs high and the others low, for $`0\le j\lt K`$. This uses between $`n+1`$ and $`2n`$ ones. For $`w\lt n`$, choosing $`j=\lfloor w/D\rfloor`$ gives padded weight $`2n+(w\bmod D)`$ even in a short final block.

**Build the selector directly.** The $`K-1`$ positive cuts $`[w\ge jD]`$ for $`1\le j\lt K`$ have total

```math
q=\min(\lfloor w/D\rfloor,K-1).
```

Use them as a list of wires with current sum $`s=q`$. For $`i=k-1,\ldots,0`$, compute the monotone threshold $`[s\ge K-2^i]`$, negate it **once**, and append $`2^i`$ occurrences of that output wire. Before this step $`s\lt K\le s+2^{i+1}`$. If $`s+2^i\lt K`$ the sum increases by $`2^i`$, otherwise it stays fixed. In either case the new sum satisfies $`s'\lt K\le s'+2^i`$. Thus the final sum is $`K-1`$, and the appended wires alone have sum $`z=K-1-q`$. For $`K=1`$ the lists are empty and the identity still holds.

The mask $`M_j=[q\ge j]\land[z\ge K-1-j]`$ selects precisely $`q=j`$. Its first factor is a cut or the constant one. Use the output

```math
f(1^n)\land\left([w\ge n]\lor\bigvee_{j=0}^{K-1}(M_j\land H_j(x))\right).
```

Below the top only the correct copy contributes and $`f(x)\le f(1^n)`$. At the top the output is the hardwired bit $`f(1^n)`$. This matters when $`D\mid n`$, since the last selected copy then receives weight $`2n+D`$, just beyond the promise. Even adversarial answers there do no harm.

The pin instead reserves zero, returning one if $`f(0^n)=1`$. Otherwise use starts $`1+jD`$, the cuts at all starts except the first, and $`[w\ge1]`$ as the first lower mask. The same appended-wire thresholds provide all complemented internal cuts. This independently verifies the joint negation step without requiring an external inverter theorem. The pin's optional clipping formula also holds since below the interval both terms vanish and above it the upper threshold forces one.

**Gate accounting.** On $L$ wires compute all thresholds by updating $`T_j\gets T_j\lor(u\land T_{j-1})`$ in descending order for each wire $u$, starting from $`T_0=1`$ and zeros elsewhere. Processing wire number $h$ updates $h$ entries. This uses $`L(L+1)`$ binary gates. All thresholds on the original inputs cost $`n(n+1)`$. Each of the $k$ successive tables and the final appended-wire table uses fewer than $`3K`$ inputs because $`2^k\lt 2K`$. Counting repeated fan-out as separate table inputs, a total size bound is

```math
K(4n)^B+n(n+1)+(k+1)3K(3K+1)+3K+2+k.
```

Only the last $k$ gates in this accounting are NOT charges. Since $`K\le n`$, this is $`O_A(n^{\max\{B+1,3\}})`$. The exponent is independent of the width and target. The saving from $`\lceil\log_2 n\rceil`$ is at least $`\lfloor\log_2 D\rfloor`$, since $`2^{\lceil\log_2 n\rceil-\lfloor\log_2 D\rfloor}`$ is an integer at least $`n/D`$. Diverging width would suffice. No uniform procedure to find the simulator follows.

## Does a sparse sequence of wide bands escape the bound?

A shortest certificate for a first NOT need not preserve hardness. For example, forcing $`u\lor v`$ by a single literal forces $`(u\lor v)\lor h(y)`$ to one, even with every input of $h$ free. Instead restrict the **monotone simulator itself**, before combining blocks.

Assume monotone $`h_r`$ on $`3r`$ bits of ordinary size polynomial in $r$ and monotone size at least $`2^{cr}`$ for fixed $`c\gt0`$ and every $`r\ge r_0`$. Test the interior of a slightly larger cube than in the pin. Set $`r=\lfloor(D+1)/3\rfloor`$ and $`b=3r`$. For large enough $r$, $`h_r`$ is nonconstant and has endpoint values zero and one. Ignore the other $`4n-b`$ coordinates. Since $`b\le n+1`$, one fixed $A$ covers this padded family at all relevant lengths, and we can fix exactly $`2n-1`$ dummy ones. Free weights $`1,\ldots,b-1`$ map into $`[2n,2n+D-1]`$. If the restricted simulator is $G$, restore the endpoints with

```math
(G(y)\land [|y|\ge1])\lor[|y|\ge b].
```

This adds at most $`2b`$ binary gates using a plain OR and AND of the inputs. Hence $`2^{cr}\le(4n)^B+2b`$ and $`D\le3r+1=O(\log n)`$ pointwise. Small $r$ means bounded $D$. Even an arbitrarily sparse sequence with unbounded $`D/\log n`$ fails. The pin's $`\lfloor(D-1)/3\rfloor`$ and $`2n`$ dummy ones include both endpoints directly and need no repair.

The ceiling needs a guarantee covering the padded hard targets at their fixed ordinary exponent. It does not constrain every single target or follow from hardness only at unrelated lengths. No host selection, randomized lower bound or external Lean build is certified here.

## Evidence and remaining decision

* [Selector.lean](Selector.lean) verifies the round count and deficit identity, mask uniqueness, endpoint logic, selected padding and interior weight bounds. All five `#print axioms` checks report only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The gate implementation, asymptotic estimates and hard family remain outside the formalization.
* [replay.py](replay.py) counts explicit binary gates and NOTs outside the templates for both conventions. It tests all widths at lengths 1 through 64 and 127 through 129, covering 4,928 partitions and up to eight NOTs. One chain representative per weight checks the symmetric selector. Both extremes of unconstrained answers bound all other choices by positivity. An initial test incorrectly required the last mask to stop at the promise. The replay separates the mask from the promise and exercises the exposed endpoint. It also checks both cube paddings. The historical `central_bands.py` separately returned 3, 6, 20 and 168 monotone tables for one through four inputs.
* [Kardeş v1, §5, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) already combines blocks with joint inversion. The displayed simulation cost $`n^{d+O(1)}(s+1)`$ for ordinary size $s$ has an exponent depending on width $d$. [Fathi, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) asks about logarithmic middle layers. [Theorem 82](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=77) concerns prescribed tasks with decrease counts supplied. Neither is needed as a proof premise. The shared index and local full texts were compared against these versions. Local semantic vectors were stale and citation coverage incomplete (arXiv metadata through 23 December 2026, S2AG snapshot 10 November). Priority remains open.
* The `middle` obligation still needs **one** monotone simulation across a growing band at a fixed exponent. Separate circuits per layer leave the within-band selection problem intact. The translation can be used conditionally for `saving`. The historical result gives no such simulator.

Replay from the repository root with the pinned toolchain on PATH.

```sh
dir=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check
(cd lean && lean "../$dir/Selector.lean")
python3 -B "$dir/replay.py"
python3 -B metrics/2026-12-25-circuits/central_bands.py
```
