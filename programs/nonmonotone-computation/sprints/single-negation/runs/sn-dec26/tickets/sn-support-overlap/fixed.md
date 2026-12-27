# Zero overlap on missed minima still permits exponential cost

**Fixed producer.** For every $`k\ge1`$ there is an increasing bit on $n=8k$ inputs, with a threshold split of size $`s=O(k^2)`$ and a specified positive producer of $L$ of size $`b=O(k^2)`$. Every proof of every missed minimum uses each raw label at most once. Yet for every valid support rule two physical matrices together require at least $`2^k`$ accepting rectangles. Each of the two matrices separately admits a cheap choice of rule. The conflict is between choices on **identical** supports. Deleting gates from this producer suffices to get $`C=O(k^2)`$ when redesign is allowed.

## Conventions and forced decisions

Use [the split and prices of TRANSFER](https://github.com/amcnamara/research-complexity/blob/8892fe929933d6a97df9db715919d758261cc9f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md) and [the physical proof convention](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/source.md#model). Identify a Boolean input with its set of one positions. Put

```math
 H=[|x|\ge p],\quad L=f\lor H,\quad U=f\land H,\qquad
 f=U\lor (L\land\neg H).
```

The source price $s$ charges all gates of the three positive circuits and the displayed combination, including one NOT. Count every physical binary AND and OR once, with free wires, fan-out, inputs and constants. Allow arbitrary depth and sharing. The producer alone is positive. A proof takes one OR input and both AND inputs, choosing independently at repeated occurrences, with no proof of zero and the empty proof for one. Its support is the set of distinct input labels used. A proof is enabled on every superset of its support. Positive evaluation is existence of an enabled proof, by induction.

The single rule $K$ sees only complete support. Let $`J_K`$ be existence of an enabled accepted proof. The rows at a physical node are proofs there. The columns are complete proof contexts with one occurrence of that node left open, pooled over all occurrences. For row support $S$ and outside support $T$ the entry is $`K(S\cup T)`$. Let $R$ sum the minimum all-one rectangle cover sizes over all these matrices including leaves. Rectangles may use arbitrary sides and overlap. Optimize $`b+R`$ over both producer and valid rule for $C$.

Validity means $`U\lor J_K=f`$ on the full cube. Thus each produced support false for $f$ must be rejected, by testing on itself. And every minimal true set $M$ missed by $U$ must be accepted. Indeed an accepted proof enabled on $M$ has a true support inside $M$, hence support exactly $M$. The rule accepts **all** proofs with that support. Conversely these two requirements suffice by monotonicity, since $L$ produces every missed minimum and $U$ is increasing. In particular accepting exactly the produced supports of size below $p$ always works.

## Four essential arms

Use four disjoint groups $X,R',Z,Y$ of raw input labels, each with two independent coordinates per position $`i\in[k]`$. Write the labels as $`x_{ia},r_{ia},z_{ia},y_{ia}`$, $`a\in\{0,1\}`$. Neither value forces the other bit. Write $X(u)$ for the $k$ labels selected by a binary word $u$, and likewise for the other groups. There are no auxiliary inputs or tags. For words $u,v$ set

```math
 E(u,v)=X(u)\cup R'(u)\cup Y(v),\qquad
 F(u,v)=E(u,v)\cup Z(u).
```

Let $f$ be the upward closure of the union of two lists, all $F(u,v)$ and just those $E(u,v)$ with $`u\ne v`$. Set $`p=4k+1`$. The minima are precisely all $F(u,u)$ and the listed $E(u,v)$. Indeed the $X,Y$ labels force the two indices in any possible containment. Every minimum is below $p$. All groups participate in minima.

Here products mean AND and sums mean OR, expanded with binary gates. Use the following positive product, with $A,B$ denoting two of the groups and $`a_{ic},b_{ic}`$ their corresponding labels.

```math
 D(A,B)=\bigvee_{j\in[k],\,c\in\{0,1\}}
 (a_{jc} b_{jc} y_{j,1-c})
 \prod_{i\ne j}
 \left[\left(\bigvee_t a_{it} b_{it}\right)
       \left(\bigvee_t y_{it}\right)\right].
```

Each proof chooses one mismatch position and uses each selected label once. Its supports are exactly $`A(u)\cup B(u)\cup Y(v)`$ for $`u\ne v`$. Subscripts such as $1-c$ pick an independent coordinate at construction time.

OR together four arms. Keep their internal gates distinct.

1. $`P\prod_i(\bigvee_t y_{it})`$ with $`P=\prod_i(\bigvee_t x_{it}r_{it}z_{it})`$. The supports are exactly the $F(u,v)$.
2. $`D(X,R')`$. The supports are exactly the listed $E(u,v)$.
3. $`Q D(R',Z)`$ with $`Q=\prod_i(\bigvee_t x_{it}z_{it})`$. A proof has support
   $`B(w;u,v)=X(w)\cup Z(w)\cup R'(u)\cup Z(u)\cup Y(v)`$, where $`u\ne v`$.
4. $`H\land\bigvee_{e\notin W_*} e`$ over the raw labels, where $`W_*=B(0^k;e_1,0^k)`$ and $`e_1`$ is the word with only its first bit set.

When $w=u$, the third arm gives $F(u,v)$ strictly containing the true $E(u,v)$. Otherwise its weight is $`4k+\mathrm{dist}(w,u)\ge p`$ by counting distinct $Z$ labels. It is **false for** $f$ since some position has no matching $x,r$ choice. In particular $`|W_*|=p`$. The fourth arm gives every high input except $`W_*`$ itself. This proves exactness for $L$ on arbitrary inputs. Each arm is essential at this OR, witnessed respectively by $F(u,u)$, a listed $E(u,v)$, $`W_*`$ and the input consisting of all labels outside $X$. The latter lacks every $x$ and has weight $6k$.

For $H$ use the prefix threshold recurrence $`D_{i,j}=D_{i-1,j}\lor(x_i\land D_{i-1,j-1})`$ in an enumeration of all labels, with the zero requirement true and impossible requirements false. It costs at most $2np$ gates. All other arms together cost $`O(k^2)`$ even as separate products. Arms 1 and 2 give a positive circuit for $f$ and hence with another AND for $U$. This accounts for both $s$ and $b$. Only arms 1 and 2 can produce a missed minimum. Every such proof uses each raw label at most once, so **every** occurrence cut in every such proof has $`S\cap T=\varnothing`$, including at leaves. The third arm can repeat labels only on other supports.

## Why changing the rule fails

Restrict the matrix at $P$ to one row per $u$ and one column per $v$ using arm 1. Its entries are $K(F(u,v))$, with every diagonal one forced. Let $I$ be the words $u$ for which some off-diagonal entry $K(F(u,v))$ is one. Among words outside $I$, no two diagonal ones can share an all-one rectangle, so this physical gate needs at least $`2^k-|I|`$ rectangles.

For each $`u\in I`$ choose such a $v(u)$. At $Q$ use row $u$ and the arm 3 column with mismatch words $u,v(u)$, choosing any one witnessing position. Their union is **the very same** $F(u,v(u))$, hence accepted. Crossing in any other row $w$ gives $B(w;u,v(u))$ false for $f$, hence rejected despite satisfying $H$. This gate needs at least $`|I|` rectangles. Summing proves

```math
 R\ \ge\ R_P+R_Q\ \ge\ 2^k=2^{n/8}. \qquad (1)
```

This uses the ordinary cross-free matching bound at each gate ([Friesen, Hamed, Lee and Theis](https://arxiv.org/pdf/1208.2920v3#page=3), (1a,b) and p. 3). What requires proof here is the allocation of words to the two matchings for an arbitrary **common** completion. Accepting all low supports makes the first matrix full. Accepting only missed minima makes the second empty. On the promise of the question, at either $d=0$ or $`d=\lceil\log_2 n\rceil`$, the proposed bound would be polynomial in $k$, contradicting (1).

## Controls

If one could decide by branch, accepting precisely arms 1 and 2 would suffice. This fails the support requirement on the optional $F(u,v)$. Instead, group arms 3 and 4 together and replace their OR by the already present wire $H$, dropping unused gates. This leaves $L$ exact. Now accept supports below $p$. All proofs through the first two arms are accepted and all through $H$ rejected. Each internal node inside one arm has a constant matrix, ORs grouping arms have a single outside context, and each shared input has just one row. Thus one rectangle per physical node suffices, including leaves. This establishes the claimed optimized upper bound without changing raw inputs.

[Charge.lean](Charge.lean) verifies the coupled counting implication and its binary-word specialization assuming the diagonal, synchronization and crossed zero premises just proved. The absent columns with $u=v$ may be padded by zeros without changing cover cost. [fixed.py](fixed.py) checks the set calculations through $k=4$, all cube inputs for $k=1,2$, and every rule on the optional entries of these two restricted tables at those two lengths. The circuit realizations and asymptotic claims are mathematical arguments above.
