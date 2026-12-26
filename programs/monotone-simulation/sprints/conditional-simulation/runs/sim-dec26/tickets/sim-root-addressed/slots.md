# A paid address for one child shared across several requests

Here is a sufficient condition for a positive interval computation with data-dependent residuals. It requires compatible **values on the same input**. It imposes no global limit on the set of addresses a gate sees across different inputs. A control with $`2^{\Theta(m)}`$ different residual data words uses just one evaluation at each depth, even with a signed source demanding every missing literal on truthful proofs. The sufficient condition is additional for the K3 seed.

## Unary address and shared wiring

Let $f$ be increasing on $m$ bits. For a span $`0\le r\le d\le m`$, use a data word $z$ on $m$ bits and a unary integer $`0\le u\le m+r`$ given by thresholds $`[u\ge j]`$. The target value is

```math
B_r(z,u)=[s\gt m+r]\lor([s\ge m]\land f(z)),\qquad s=|z|+u .
\qquad (1)
```

In particular $u=m-p$ gives the clipped interval from $p$ through $p+r$. At the root set $`z=x`$ and $r=d$. One positive comparator for (1) gives all starts by hardwiring the address. If $f$ rejects zero, the rank taking value zero there and $`\lfloor(|x|-1)/(d+1)\rfloor`$ elsewhere has width $`\lceil m/(d+1)\rceil-1`$. Use those interval starts $`1+i(d+1)`$ for odd cuts and weight thresholds for even cuts. All cuts can be bought for at most $m+1$ copies plus $O(m^2)$ gates.

Specify $V$ physical computations, called slots, with a distinguished root. They form a DAG going to smaller spans. Each slot $v$ has **one** data and address tuple $`(z_v,u_v)`$ computed by a common positive circuit on the original data and unary root address. A slot can receive the data after a mask and an address shifted by a count. The tuple must be bound even when several parents use this slot. Each requested output has a single value for all concurrent consumers. Include in the common circuit the positive enables $`e_{viw}`$ for routing child $w$ to the negative input at coordinate $i$ of $v$. Let $T$ count all these preprocessing gates, $E$ count the routed triples, and $`P_v`$ be a positive DAG on both lists of signs, exact for $f$ on complementary pairs. Write $`s_v`$ for its size. The suppliers here depend only on original inputs, so no circular wiring is implicit.

Use $`b_w=B_{r_w}(z_w,u_w)`$ to state the two endpoint tests. These semantic values are for the proof only. In the circuit use the single computed child output in their place. For positive span define

```math
N_{vi}=\bigvee_{w}(e_{viw}\land b_w).
\qquad (2)
```

An empty OR is zero. It suffices to check all slots at just the following two types of **root** inputs.

* For $f(x)=1$, use $`u=m-|x|`$.
* For $f(x)=0$, use $`u=m+d-|x|`$.

At every slot of positive span whose own sum lies in $`[m,m+r_v]`$, require the following.

1. If $`f(z_v)=1`$, some subset of the negative positions enabled in (2) suffices for $`P_v`$ to accept with positive inputs $`z_v`$.
2. If $`f(z_v)=0`$, some superset of those enabled positions still gives rejection by $`P_v`$.

These are joint tests at the slot. It is enough to cover a truthful accepting proof in the first test and keep every present bit's negative low in the second. We permit both inconsistent positive and negative literals when the actual signed gates tolerate them. Checking each bad literal separately would be insufficient, since two of them can meet at an AND. For example, ORing the term $`z_iN_i z_jN_j`$ into a truthful signed representation preserves ordinary correctness and can make a simultaneous pair of errors fatal on a no word containing $i,j$.

## Construction and price

At span zero substitute $`[|z_v\setminus\{i\}|+u_v\ge m]`$ at every negative input. These are the exact complements when the sum equals $m$. At positive span use (2) with the already computed children. Wrap every slot's answer with the two thresholds in (1). On each tested root input induction in the DAG gives the semantic value of every slot. Outside its own interval clipping forces it. Inside, the two tests and positivity of $`P_v`$ apply. A supplied negative bit can depend on many parents' inputs, yet its value at the binding is unique.

For fixed $x$ the actual root circuit is positive in the unary address. On a yes it accepts at $`m-|x|`$ and therefore everywhere above. On a no it rejects at $`m+d-|x|`$ and everywhere below. Clipping forces the two exteriors. This proves (1) for **all** root addresses. There is no need to select the correct proof in the DAG.

With $`V_0`$ zero-span slots the cost is at most

```math
T+2E+\sum_v s_v+O(Vm^2+V_0m^3).
\qquad (3)
```

Compute all thresholds of the data and address concatenation by prefix counting. Use a separate quadratic table per omission at span zero. One AND and at most one OR per routed triple suffice. A child used under several guards is paid for once. If the desired data or unary address differs for two uses, (3) requires separate bindings or an independent proof that one common value meets the tests. The maximum cost of one chosen path would omit this issue.

**Local sufficient rule.** A convenient way to discharge the simultaneous tests is to have the same rule work on every local input inside its interval. For a child of span $r-1$ use a positive retained word $`z'\subseteq z`$ and a positive unary address $u'$. If a true parent needs its response, $`f(z')=1`$ and $`|z'|+u'\ge m`$ suffice. For a false parent where any enabled request is at a present bit, require $`|z'|+u'\le m+r-1`$. Monotonicity of $f$ gives the false child. This last debit is needed only once per shared child, regardless of how many present coordinates route to it. It ensures simultaneous rejection for arbitrary exact signed sources.

For example take $`z'=z\cap K`$ and $`u'=\min(m+r-1,u+|z\cap D|)`$ with positive keep and delete flags. Before saturation, the change to the sum is exactly the number of present positions with **both** flags less the number with **neither**. A nonnegative change suffices on a required accepting route that retains a witness. A decrease of at least one suffices for a rejecting route that would supply a spurious negative. Saturation preserves both implications. Flags need not form a partition, and the masks and enables may use the address. If a fixed number $b$ of such paid children per call works through depth $d$, even a tree needs at most $`\sum_{j=0}^d b^j`$ bindings. At $`d=\Theta(L)`$ and constant $b$ this is a fixed polynomial in $n$. A polynomial DAG of compatible shared slots is also sufficient when simple unfolding is too large.

For K3 the [ordinary restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md) under eventual $`n^A`$ ordinary size supplies each $`s_v\le 2n^A`$ by propagating both signs. Polynomial $V,T,E$ satisfying the tests through depth $`\Theta(L)`$ would give one seed rank of width $`O(m/L)`$ at a common polynomial price. The compatible preprocessing and responses have not been derived from the ordinary size premise.

## Control with one evaluation at each depth

Let $m$ be even, group the bits into disjoint pairs and take $f$ to ask for at least $k$ complete pairs with $`1\le k\le m/2`$. Use the same signed source at every node,

```math
P(z,N)=\left(f(z)\land\bigwedge_i(z_i\lor N_i)\right)
\lor\bigvee_i(z_i\land N_i).
\qquad (4)
```

On true signs every accepting proof requires all absent positions. Any one conflicting present bit on a no input forces a wrong answer. Use one child for **every** negative wire together. With $s$ as in (1), let

```math
z'_i=z_i\land z_{\mathrm{mate}(i)},\qquad
u'=\min(m+r-1,\max(0,s-2k)).
\qquad (5)
```

Every unary bit of this address is a positive count threshold. We have $`f(z')=f(z)`$ because exactly the complete pairs remain. At a yes in the interval, $`|z'|\ge2k`$, so $`|z'|+u'\ge m`$. At a no, $`|z'|\le2k-2`$ and $`s\le m+r`$, so $`|z'|+u'\le m+r-1`$. This also holds if the address was rounded up to zero, since $`2k\le m`$. Thus one child supplies all ones at a required yes and all zeros at a required no. It passes the stronger local rule, even though many negative inputs are inconsistent on yes words. The receiving gate need not detect the first inconsistency.

For $`4\mid m`$ and $k=m/4$, already at weight $m/2$ the words consisting of $k$ complete pairs give $`\binom{m/2}{m/4}=2^{\Theta(m)}`$ different retained words and complementary deletion sets at one port across inputs. The consumer reads the retained data directly. No computation of their negative signs is required to choose the deletion set. A single chain of $d+1$ slots costs $`O(d m^2+m^3)`$ gates here including all unary shifts and the final omissions. This control has an easy positive answer as well. It tests sharing for the **prescribed** signed source, with no lower bound for that function.

## Comparison to a single ordered address

[SYNTH's comparison (3)–(5)](https://github.com/amcnamara/research-complexity/blob/7cd90a9660f9dabd5057ff02d15f62c3504cdf4a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md#why-the-carry-does-not-require-a-negative-wire) uses the input of each deleted NOT and a substituted bit. At the first equal pair the strict order of the desired total is fixed. A backward majority fold may therefore force its common bit. All consumers of a single removed NOT have the same intended replacement, and [the readout](https://github.com/amcnamara/research-complexity/blob/7cd90a9660f9dabd5057ff02d15f62c3504cdf4a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md#inputs-and-conclusion) still buys separate passes for separate queries.

For (1) an equal pair $`z_i=N_i=1`$ can instead occur at **either** answer if a candidate replacement is unrestricted. Take the function $`f(z)=z_2`$, four input bits and the negative of the first bit supplied by $`[|z|\ge2]`$. The low yes $1100$ and upper no $1011$ give the same equal pair $11$ in the interval from two to three. One can add a redundant $`z_1\lor N_1`$ factor to the source to make this its first negative use. A majority override there gives a wrong result on $1011$. A gate that answers one exact residual question cannot simply emit different bits for two consumers. For example deleting coordinate one or two from $10$ gives opposite OR answers. Equation (2) accounts for this by paying for separate bindings or by proving the **same** answer suffices under both guards. The count in (3) does not expand the DAG into paths.

## Verification

Run from the repository root.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed
python3 -B "$p/slots.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Slots.lean")
```

[Slots.lean](Slots.lean) checks the local substitution rule, diagonal extension and both inequalities for (5). Each Lean 4.19.0 report uses `propext` and `Quot.sound`. Induction over the physical DAG, monotonicity of the wiring and the size analysis are hand arguments.

[The gate replay](slots.py) actually builds binary DAGs, including the two clauses of (4), unary addresses, free fan-out, one child per level and individual final omissions. It checks every initial data word and every unary address on 50 circuits with $m$ from two through eight and depth zero through four. In 66,180 rows there are 211,060 checked slots, 8,697 yes slots in their interval with conflicts and 7,924 yes slots there serving multiple missing positions from one child. The last example at $m=8$, $k=d=4$ uses 5,371 binary gates.
