# A visible completion costs decision-tree depth in ranks

**RANK · reuse · candidate.** A conversion may try to move the input to a convenient Hamming layer, expose the new input and the layer, and appeal to monotonicity to justify the answer. Even with unlimited gates, every such exact conversion needs at least $D(f)+1$ common ranks, where $D(f)$ is ordinary deterministic bit-query depth. This rules out a growing NOT saving for this rule on the fixed K3 and on native HC. Permitting up to $d$ weights per named band divides the obstruction by at most $d$. A circuit that only evaluates the answer can avoid the requirement.

## What has to share the rank

Use the [common model](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/negation-bounds.md). At each length there is one exact nonuniform DAG on the original bits, with binary AND and OR, unary NOT including input NOTs, free fan-out, wires and constants. Assume eventual ordinary size at most $`n^A`$ for fixed $A$ when asking for an efficient conversion. The obstruction below is independent of that assumption. No restriction is placed on depth, sharing, choice of witness or rewrites that retain the indicated wires.

Let $z$ comprise the answer and all required bits of the choice. A relation on choices permits **one** selection $z(x)$ from each nonempty fiber, consistent across all the cuts. Use one integer rank $`0\le r(x)\lt K`$ and require the following functions to have a common positive DAG on the entire cube, including inputs outside each selected layer.

```math
E_i=[r\ge i],\qquad
H_{i,b}=[2r+z_b\ge 2i+1]
        =[r\gt i]\lor([r=i]\land z_b),\qquad 0\le i\lt K .
```

Set $`E_K=0`$. Write $m$ for the number of output bits including the exposed choices and $S$ for total positive size. Individual bounds are sufficient with the cost of the union charged. Use polynomial $m$ and a fixed polynomial in $n$ for $S$ at each fixed $A$.

* **Receiver.** Bisect the $K$ possible ranks with a balanced binary tree. At each depth OR the internal-node flags ANDed with their midpoint tests $`E_i`$. Invert the resulting bit once. For each active internal node AND its flag with the bit or its inverse for the two children. A finished leaf retains its flag. Exactly the correct leaf is live at the end. The internal nodes cost at most $4(K-1)$ binary gates and $`\lceil\log_2 K\rceil`$ NOTs in total. The answer costs at most $2K-1$ binary gates, by masking the corresponding odd cuts with the leaf flags and ORing. The other bits cost at most $`(m-1)(2K-1)`$ more. For $K=1$ the sole flag is free. Any producers used to form the cuts count in $S$.
* **Converse.** In any circuit of size $s$ with $q$ NOTs, take the zero-based lexicographic rank of the attained words of inputs to the NOTs in topological order. This gives $`K\le 2^q`$. For a comparison with a word, freeze the NOT outputs to its complements. Sweep backward through the frozen inputs to those gates, starting at the frozen output bit for an odd cut and one for an even cut. Use OR at a zero in the word and AND at a one. The first differing input decides the comparison, since all earlier guesses are right. With no difference the starting bit passes through. The sweep uses at most the freed gates. This is [Fathi, Lemma 7 and (6), pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) applied to each wire with the **same** word order. Thus $`S\le K(m+1)s`$ suffices by separate copies. Every internal wire can be exposed with no increase to the original circuit size.

Consequently a growing saving from $`\lceil\log_2 n\rceil`$ at polynomial size for this interface is equivalent to $K=o(n)$ with polynomial total cut size. Omitting the auxiliary bits gives the scalar criterion, with **free** choice of rank. The fixed-degree condition rules out substituting a growing saving into a separately polynomial fixed-saving bound.

## The completion rule

Let $f$ be increasing. Require wires for a word $y(x)$, a one-hot band name $a(x)$ and the answer. Each name specifies a set of at most $d$ distinct allowed weights, with $d\ge1$. No ordering, disjointness or common partition is needed. The rule on each input is

```math
|y(x)|\in B_{a(x)},\qquad f(y(x))=f(x),\qquad
\begin{cases}
 x\le y(x)&\text{if }f(x)=0,\\[0pt]
 y(x)\le x&\text{if }f(x)=1 .
\end{cases}
```

This is a zero certificate on the missing coordinates of a no completion, or a one certificate on the present coordinates of a yes completion. A positive circuit correct on the named band can be trusted on that word. If there are $p$ bands with positive evaluators of sizes $`s_j`$, exposed $y,a$ suffice at extra cost at most $`\sum_j s_j+2p-1`$ binary gates and no NOTs by parallel evaluation and one-hot masking. Evaluating both signs of an ordinary source at a **single** weight is also polynomial. For weight $j$ the complement of bit $i$ there is the test for at least $j$ ones among the other bits. Together these tests use $`O(n^3)`$ positive gates by counting prefixes once per omitted bit. Propagating both signs of each source gate then costs at most twice its size per layer. These prices presume the chosen wires have already been paid for.

**Claim.** With $K$ ranks as above,

```math
D(f)+1\le dK\le d\,2^q
```

where the second inequality uses the rank of a circuit with $q$ NOTs. The first only requires monotonicity of the cuts. A code from an antichain works as well as one-hot. Exposing both signs of $y$ already gives the single-weight conclusion without a layer name.

**Refinement.** The even cuts make $r$ nondecreasing. For $x\le x'$ of equal rank, the odd cuts make every exposed bit nondecreasing. Hence $a$ is unchanged and $`y(x)\le y(x')`$. Number the allowed weights in each band increasingly from zero and let $h(x)$ be the index of the chosen weight. Put

```math
R(x)=d\,r(x)+h(x).
```

This is nondecreasing, takes values from zero to $dK-1$, and comparable points of equal $R$ have **the same word**. Indeed comparable words of equal weight coincide. This refinement is only a counting argument. It assumes no new circuit for $R$. The same argument allows capacities $`d_i`$ bounding the number of weights per name at rank $i$, replacing $dK$ by $`\sum_i d_i`$ and $dr$ by the sum of the earlier capacities. If both signs are present, constancy follows immediately at equal $r$.

**Two conflicting completions.** On any subcube $[u,v]$ with opposite endpoint answers, write $b=y(u)$ and $t=y(v)$. Then $u\le b$, $t\le v$, $f(b)=0$ and $f(t)=1$. So $`t\nleq b`$. Pick a coordinate $i$ with $`b_i=0,\ t_i=1`$. This bit is free. In the child with $`x_i=1`$, the bottom rank $R(u)$ is impossible. A point at that rank would have word $b$, hence answer zero and $x\le b$, a contradiction. In the child with $`x_i=0`$ the top rank $R(v)$ is impossible by the dual argument. The two completions can lie **outside** the subcube. The contradiction uses their original full-cube answers.

Query $i$ and recurse. Each child loses at least one unit of endpoint rank difference. A rank difference of zero forces a constant answer throughout the interval, as do equal endpoint answers. Induction gives a bit decision tree of depth at most $R(v)-R(u)$ on each interval. At the full cube this proves the bound. The tree witnesses a lower bound on resources. No efficient way to find it is assumed.

## Consequences on the same lengths

For $H_v$ on $`n=\binom v2`$ edge inputs let $`h=\lceil v/2\rceil`$. Keep only the edges inside one fixed set of $h$ vertices and set all others to zero. For $h\ge2$ this is AND of $`M=\binom h2`$ bits. Its all-ones path must read each of them or a flipped unread bit would give the same leaf. Thus $D(H_v)\ge M$.

For the fixed K3 take $`w=\lfloor\sqrt{n/8}\rfloor`$ and $`M=\binom{\lceil w/2\rceil}{2}`$. For every sufficiently large length, setting the two recursive branches to opposite endpoints leaves $H_w$ by [Kardeş v1, Lemma 3.1 and Theorem 3.2, (6)](https://arxiv.org/pdf/2612.00464v1#page=7). This works with the given seed choices and ignored inputs. Restrict that block as above. Fixing inputs never increases bit-query depth. No assumption that the completion respects the restriction is needed.

It follows in both rows that

```math
K\ge\left\lceil\frac{M+1}{d}\right\rceil,\qquad
q\ge\left\lceil\log_2\left\lceil\frac{M+1}{d}\right\rceil\right\rceil .
```

Here $M/n$ tends to $1/4$ on native triangular lengths and $1/64$ on K3. Every bounded-width implementation of this form loses the prospect of a growing saving, even with arbitrary nonuniform redesign inside the rule. A saving of $c(n)$ from $`\lceil\log_2 n\rceil`$ requires $`d\ge (M+1)2^{c(n)-\lceil\log_2 n\rceil}`$. In particular the K3 comparison budget $`j=\lfloor\log_2(Q/m_{\rm seed})\rfloor`$ needs $`d\ge (1/4-o(1))m_{\rm seed}`$ using $`Q=\binom w2`$ and the benchmark prime $`m_{\rm seed}`$. This is necessary only for these exposed completions. It supplies no polynomial-size positive evaluators at those widths.

## Sharpness and boundary

On the two-bit AND, the no at $00$ can use either $01$ or $10$ at weight one. The no at $01$ forces the first, the no at $10$ forces the second. A single rank for all three points cannot support those choices even if the completion is unsigned. Each chain separately admits a common no completion.

For AND on $n$ bits, $D=n$. For any positive $d$, partition weights zero through $n$ into consecutive blocks of at most $d$ weights. Take $y=x$, label its block and use the block index as $r$. All cuts are polynomial. Even cuts are weight thresholds. On rank $i$ use a constant for each label bit, the input wire for each word bit and AND for the answer. For any such positive bit $g$ use $`E_{i+1}\lor(E_i\land g)`$ as its odd cut. This attains $`K=\lceil(n+1)/d\rceil`$ at polynomial size, including the endpoints. The scalar AND uses no NOTs.

If only a layer name and existence of an appropriate word are required, every no for AND can name weight $n-1$ and the yes can name $n$. The two flags use just one NOT. Thus existence, an unsigned visible word with a named layer, and the scalar answer have different costs. A binary field whose codewords can increase need not be stable. A decoder exposing one-hot flags must itself be counted. Many alternative words used in parallel without committing to one, raw band answers, and unrestricted scalar circuits are outside this lower bound. The [fixed-saving construction, §5](https://arxiv.org/pdf/2612.00464v1#page=10) has no obligation to return such a word. The unrestricted K3 and HC upper budgets remain open.
