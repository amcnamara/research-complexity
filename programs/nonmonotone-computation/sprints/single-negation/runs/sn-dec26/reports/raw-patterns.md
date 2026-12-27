# Raw ballots for an arbitrary guard

**Supervisor candidate, 27 December 2026.** Use one increasing output on the full cube. Write $`S_j`$ for minimum exact size at most $j$ NOTs, counting binary AND, OR and unary NOT gates once each including input negations. Constants, wires, inputs and sharing are free. Allow arbitrary nonuniform redesign and depth.

Take a nonconstant bit $`f(x)=H(x,\neg G(x))`$ on $n$ bits with positive $H,G$, source size $s$ including the NOT, and an ordinary circuit of size $`u\le s`$ for the same bit. One can always use $u=s$. Put $D=n+u+1$. There is a simple bipartite pattern of bounded degree with $`t=\Theta(D)`$ edges, maximum induced matching $`r=2^q-1`$, and $`t\lt 2^{q+1}`$. There is **one** increasing bit $g$ on $N=O(nD)$ bits, of the form $`U\lor(L\land\neg K)`$ with positive $`U\le K\le L`$ of joint price $O(D(n+s))$. Give every vertex a separate raw block. For the increasing ballot

```math
T=\bigvee_{ij}\left(U(x_i\lor x_j)\lor g(x_i\land x_j)\right)
```

we have, for an integer $`1\le L_+=O(D)`$,

```math
S_{q+1}(T)=O(D^2(n+s)),\qquad
S_0(f)\le 2(n+1)L_+\big(S_q(T)+1\big).                         \qquad (1)
```

The second bound tests **all** circuits with raw access. Thus a uniform polynomial bound at $`q=\lceil\log_2(r+1)\rceil`$ in block length, number of edges and supplied source price, even just on these examples, implies polynomial last-NOT deletion. Only inputs used by the source need be retained, so $n=O(s+1)$ suffices. Conversely polynomial deletion applied to $g$ gives a positive circuit on each meet and the joins are already positive. Constants pose no issue.

## Public problem and graph

Use [the two-verifier pattern](../tickets/sn-pattern-rank/forcing.md) at `841d96b96` with the **same bit** on both sides. The public yes set is $f=1$ and the no set is $f=0$. The ordinary circuit and its complement verify the two sets without witnesses. Thus the minimum positive separator is exactly $`S_0(f)`$. No external hard graph premise enters (1).

To specify the resources, split fan-out by binary trees of equality constraints. Use separate variables on each side and one group of local assignments per input, constant, gate or equality, and one output pin requiring acceptance. Write $a,b$ for the numbers of groups, with $`a+b=\Theta(D)`$ counting the given gates. Conflict joins distinct alternatives of the same group or assignments on the same side disagreeing on a shared variable. Across sides join just public input alternatives assigning one on the yes side and zero on the no side at the same position. Each group has at most four alternatives and each variable occurs in at most three groups. The conflict degree is at most 28. A full independent choice would give a yes word below a no word. Evaluating on the same yes word and omitting the no pin gives independence number $a+b-1$.

Make 32 disjoint private edges per alternative, with all cross edges in both directions for conflicts. The maximum induced matching is $`R_0=32(a+b-1)`$. The lower bound uses private edges. For the upper bound label packed private edges by copy number and packed cross edges by a proper 32-coloring of their left alternatives. Within a label the left alternatives are distinct and independent. A cross excludes every other edge with that left alternative. A private right endpoint excludes all conflicting left alternatives. Two crosses of the same color have nonconflicting left alternatives.

With $`t_0`$ edges so far, take the least $q$ with $`2^q-1\ge\max(t_0,R_0+1)`$. Add $`h=2^q-1-R_0`$ isolated pairs. This gives the claimed $r,t$. Designate all private yes-side edges as slots. Mark all slots except that an input alternative assigning one is marked by its public bit. No other edge is marked. On a yes word the marks contain an induced matching of size $`L_+=32a`$. On a no word the no computation and padding give $`L_-=32b+h`$ packed edges apart from **every** mark, meaning no shared endpoint and no cross. Thus $`L_++L_-=r+32`$. Let $F$ on the $m=O(D)$ slots join non-apart pairs. Its maximum degree is at most 896.

## A single positive validation circuit

Adapt the coupled labels in [sn-clip-ballot](../tickets/sn-clip-ballot/lift.md) at `4180d63c4` and [sn-clip-sharing](../tickets/sn-clip-sharing/lift.md) at `901f4fef4`. Here the new guard can test presence directly. We make no claim that it is a weight threshold.

In one raw block put a type for each slot $i$, consisting of a marker, data $`X_i`$ on $n$ bits, and one port per incident edge of $F$. A port has $2n$ positions each with two independent raw wires for zero and one. Presence $`P_i`$ requires the marker and at least one sign at every position of every port of this type. Empty conjunctions pass. Put $`A=H(\cdot,0), B=H(\cdot,1)`$. Set

```math
K=\bigvee_i(P_i\land G(X_i))\ \lor\ [\text{at least two types present}].
```

Let $V$ be the OR of the following positive signals.

* $`P_i\land A(X_i)`$ for each type.
* Joint presence for every distinct nonadjacent pair.
* For every edge $ij$ of $F$ in a fixed orientation, require joint presence and the following test. XOR the two ports bitwise to get two consecutive words $`v_i,v_j`$ in signs. Test
  $`f(v_i)\lor f(v_j)\lor[X_i\not\subseteq v_i]\lor[X_j\not\subseteq v_j]`$.

Each XOR sign is the OR of the two corresponding sign conjunctions. Run the ordinary circuit on signs with De Morgan rules and swaps for NOTs. Noncontainment uses a data one with a decoded zero. For a present pair, select one available sign at each position. The positive circuit dominates the result on this selection even on contradictory signs. If $`f(X_i)=1`$, either containment fails or $`f(v_i)=1`$ by monotonicity. Hence any second present type forces $V$ in this case.

Take $`U=K\land V`$ and $`L=K\lor\bigvee_i(P_i\land B(X_i))`$. Then

```math
g=U\lor(L\land\neg K)=U\lor\bigvee_i(P_i\land f(X_i)).             \qquad (2)
```

At low guard every present type has old guard zero. At high guard a single present type has old guard one, and multiple types use the pair argument. This proves (2) on the full cube, hence monotonicity. The length is $`m(n+1)+8n|E(F)|`$. The cost is $`O(m(n+s)+m^2+|E(F)|(n+u))`$, as claimed.

Draw independent $`X_i`$ from any law on rejections of $f$. For each oriented edge independently choose a uniform $2n$-bit word $R$. Use exact signs of $R$ at the first port and of $`R\oplus(X_i,X_j)`$ at the second. Let $`\pi_i(x)`$ keep only type $i$, set its marker and these fixed port constants, and put $x$ on its data. Then $`g(\pi_i(x))=f(x)`$ identically. Conditional on **all** data, the port lists on any independent set are independent uniform words since no edge contributes twice. Thus the projections there are independent of the data and $`Z_i=\pi_i(X_i)`$ are mutually independent there. Every $`Z_i`$ rejects. A join along an edge activates exactly two types, decodes the actual rejecting data and has $V=0$. This coupling precedes the public word.

## Extracting a positive circuit

Apply [the finite extraction argument (18)](../tickets/sn-clip-ballot/lower.md) with the projections above. Here are details to check the changed hypotheses. Write $`p=S_q(T)`$. Suppose $`S_0(f)\gt 2(n+1)L_+(p+1)`$. There is a law on maximal rejections under which every positive cover of $f$ of price at most $p$ accepts with probability greater than $`1-1/(2L_+)`$. Otherwise repeatedly take the uniform law on surviving maximal rejections and discard at least that fraction $`1/(2L_+)`$ using one such cover. After $`2(n+1)L_+`$ steps fewer than $`2^n e^{-(n+1)}\lt1`$ remain. The conjunction computes $f$ within the forbidden price. A cover only has to accept all true inputs. Restricting along each fixed projection transfers the probability bound to covers of $g$ on each marginal.

Let $W$ be the integer with digits the NOT inputs in topological order, most significant first, of a price-$p$ circuit for $T$. Then $`W\le r`$. The [frozen cuts](../tickets/sn-raw-ballot/extraction.md) $`[W\ge i]`$ and $`[2W+T\ge2i+1]`$ each cost at most $p$ positively. Freeze the NOT outputs to complements of the digits of $i$ and fold frozen guards backwards by OR at zero and AND at one, starting respectively from one or the frozen output. The first different digit decides and has the correct prefix. Use constants out of range. In particular $W$ is increasing.

Fill both endpoints of each marked slot with its $`Z_i`$, leaving others zero. Every subset of these placements rejects by (2), the coupled joins, and $`U\le g`$. From a rejecting state with $`W\ge i`$, fill an edge apart from all occupied edges with the same $z$ at both endpoints. The answer becomes exactly $g(z)$ by the diagonal and $g(0)=0$. The odd cut at $i$ therefore covers $g$. A rejecting draw accepted by the cut forces $`W\ge i+1`$.

* On a no word $`W\lt L_+`$ for every drawing. Otherwise add the $`L_-`$ apart edges successively, choosing a rejecting advance each time from any marginal. This exceeds $r$.
* On a yes word start with only the chosen packing, inserting it one edge at a time. Conditional on the past each next draw still has its marginal. The probability of failing a required advance is at most $`1/(2L_+)`$ at each step. With probability at least half, $`W\ge L_+`$. Filling the remaining marked slots preserves this inequality.

For fixed draws the placement uses only constants and positive public wires. OR the even cuts at $`L_+`$ from $2(n+1)$ independent drawings. A union bound over the public cube gives an exact positive circuit for some choice, contradicting the assumed price.

## Upper budget and scope

On meets count $L$ and $K$ separately. The answer is the OR of the join tests and strict excess of the first count over the second, since $`K\le L`$ and meet $U$ implies join $U$. Compute all count thresholds positively by insertion in $O(t^2)$ gates. Follow [the binary comparison](../tickets/sn-pattern-rank/ballots.md) for $q+1$ levels. For each prefix AND its active flag with the second count threshold for its upper half. These are the upper child flags. Complement their joint OR once per level and AND it with each active flag for the lower children. Exactly one prefix stays active. At the leaves test the first count against the selected value plus one. This costs $`O(2^{q+1})`$ additional gates, besides $O(tD(n+s))$ for the block operations. This proves (1).

Larger $q$ with the same inequality for padding also work, with $`t=\Theta(2^q)`$ and unchanged types. For any fixed $`0\lt\alpha\lt1`$, count ignored input bits toward length $P$, choose $`P=(n+s+2)^k`$ with $`k\alpha\gt1`$ and $`k(1-\alpha)\gt2`$, and take $`q=\lfloor\alpha\log_2 P\rfloor`$. Eventually $O(tnD)$ fits in $P$ and the upper budget costs $`O(P^2)`$. A universal polynomial simulation at this schedule on these padded examples suffices as well.

## Separating the pattern size from the supplied price

Here is a second choice when $s$ could dwarf every polynomial in $n$. As in [the weight-split transfer (13)](../tickets/sn-clip-sharing/transfer.md) at `5ba1a6799`, use a separate public bit. One may use that complete-host bound directly. Alternatively use only the [marker separation estimate](../tickets/sn-change-language/separator.md) at `27bef279a` as applied to the full $F$ in [the marker family](../tickets/sn-clip-misses/transfer.md). Choose a prime $z$ between $(n+2)^6$ and twice this number. Its public length $j$ is $O(z^2)$, and the positive minimum is greater than $`z^{\lfloor z^{1/5}\rfloor/40}`$. The ordinary circuit has polynomial size in $z$ by the membership test there. Thus both verifiers and the new pattern have size polynomial in $n$ alone. Keep the original $f$ as the **data** in (2), using $u=s$ to validate. Now $N,t,L_+$ are polynomial in $n$ and the price of the supplied source and the upper budget are each at most $`\mathrm{poly}(n)(s+1)`$.

Indeed the same drawing argument, if the bound on $`S_0(f)`$ in (1) fails, would give a public circuit of cost at most $`2(j+1)(p+1)`$. Since $`S_0(f)\le(n+1)2^n`$ by enumeration, failure implies $`p+1\le2^n`$. The public lower bound exceeds $`2(j+1)2^n`$ eventually. This proves (1)'s extraction inequality with a loss polynomial in $n$ **even for an expensive ordinary circuit**, subject to the stated marker estimate. Bounded lengths can use the original construction with a minimum ordinary circuit. This use of the public lower bound is optional for the equivalence.

For a price test use [the marker family (3)](../tickets/sn-clip-misses/transfer.md) at `8892fe929`. The selected clip has ordinary size polynomial in $n$ by the same membership test and weight comparisons. Hence $D,N,t$ are polynomial in $n$. Using that hand proof, $`n=k^{o(1)}`$ for its price parameter $k$, so (1) gives

```math
S_{q+1}(T)\le k^{1+o(1)},\qquad S_q(T)\ge k^{2^{1/5}-o(1)} .
```

The same price conclusion for a weight split follows conditionally on [the separate recovery construction (7)](../tickets/sn-clip-sharing/lift.md) in place of (2), since its length is polynomial in $n$ here and source price at most polynomial in $n$ times $s+1$. This application needs no sparse matching premise. A fixed power gap leaves universal polynomial deletion open.

[Python](raw_patterns.py) checks 107,024 port cases, 6,912 three-slot path samples including independence, and 49,974 cut comparisons with arbitrary frozen suffixes. [Lean](PatternGuard.lean) checks the gate identity given the local implications, the containment alternative and an arithmetic rise. The constructions, probability argument, cost bounds and applications are hand arguments. No independent verdict or priority claim.
