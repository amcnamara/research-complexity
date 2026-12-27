# A single order comparison on a path tests a table in the sentence

**SYMMETRY · bounded disagreement.** The input to the inspector is the text of a sentence and a unary size bound. The input to the sentence is a digraph with an auxiliary order. The two domains of names may even have different cardinalities. We give a fragment where only one path up to isomorphism can witness failure and the order changes just one comparison. A table in the text controls whether this comparison matters.

## Fixed syntax and variable slots

Take $`m\ge 1`$ description names $`[m]=\{1,\ldots,m\}`$. Fix finitely many Boolean relations $`B_R`$ of positive arities $`r_R`$ bounded by a constant $r$. In the application they are the six relations from [Atserias, Bulatov and Dawar, ICALP 2007, Definition 1](https://www.cl.cam.ac.uk/~ad260/papers/abd-icalp07.pdf#page=4) for the two-element group and arities one through three. A table $A$ contains one bit $`A_{R,\bar i}`$ for each relation and each **ordered** tuple $`\bar i\in[m]^{r_R}`$, including repetitions. Write $`A\to B`$ if one function $`f:[m]\to\{0,1\}`$ sends every marked tuple to its specified relation.

Pick $`d\ge2`$ with the description, independently of the later bound $n$. The output $`\varphi_{A,d}`$ is first-order over one binary edge relation $E$ and an auxiliary strict linear order. No table or constants are added to the structure vocabulary. Here is its expansion rule.

1. Existentially list $d$ pairwise distinct vertices $`p_0,\ldots,p_{d-1}`$. Require $`\forall z\,\bigvee_{h\lt d} z=p_h`$ and require exactly the directed path edges by the following conjunct.

```math
\forall u\,v\ \left(E(u,v)\ \leftrightarrow
  \bigvee_{0\le h\lt d-1}(u=p_h\land v=p_{h+1})\right).
```

2. Write $`s=p_0`$ and $`t=p_1`$. Require $`s\lt t`$. Existentially bind $`x_1,\ldots,x_m`$, each restricted by $`x_i=s\lor x_i=t`$. For $`b\in\{0,1\}`$ use $`e_0=s`$ and $`e_1=t`$.
3. Conjoin the following for **every** slot, with $R$ and $`\bar i`$ fixed in that occurrence. A disjunction over no patterns means false.

```math
\neg M_{R,\bar i}\ \lor
  \bigvee_{b\in B_R}\ \bigwedge_{h=1}^{r_R}
         (x_{i_h}=e_{b_h}).
```

Use $`M_{R,\bar i}`$ equal to the text $`s=s`$ for a one and $`s=t`$ for a zero. With fixed-width distinct variable tokens, give the tokens of $s$ and $t$ the same prefix and final bits one and zero respectively. The slot bit then appears literally as the last bit of the right-hand token. All delimiters, indices, pattern lists, binder order and text positions are fixed for $`(m,d)`$. Changing a bit changes only its slot. Equivalently, print the fixed template and fill its holes in lexicographic order. This choice permits direct extraction of the entire table. The encoding never computes the existence of $f$.

There are $`q(m)=\sum_R m^{r_R}`$ slots. For fixed relations, printing, reading and checking the template take polynomial time in $`m+d`$. Its bit length is $`O((q(m)+m+d^2)\log(m+d))`$ with binary identifiers. This uses a fixed finite token alphabet and a fixed convention for grouping connectives. A permutation of $`[m]`$ moves slot bits by its componentwise tuple action. It does not have to preserve the order of characters on the page.

## Exact threshold

Let $`\mathrm{Fail}(\varphi,1^n)`$ mean that a single structure of size at most $n$ admits two linear orders giving different truth values. The inspector in [the program](../../../../../../STATE.md) answers its complement. Then

```math
\mathrm{Fail}(\varphi_{A,d},1^n)
\quad\Longleftrightarrow\quad d\le n\ \land\ (A\to B).                 \qquad (1)
```

If the orders disagree, one accepts. Its path list exhausts the domain, forcing size $d$. Each $`x_i`$ chooses a unique bit because $`s\ne t`$. Every marked clause witnesses a permitted local pattern with precisely those bits. Repeated occurrences of an index share their value, so the choices define a single map $f$.

Conversely use the path of size $d$ in its own order and put $`x_i=e_{f(i)}`$. Every clause holds. Swap just ranks zero and one. The source and its sole out-neighbor are forced by the edge relation, so no new path list can rescue $`s\lt t`$. The two orders see precisely the same edges. Other sizes and malformed paths reject in all orders, including any allowed empty structure. This proves (1) and makes the first failure exactly $d$ when it exists.

One can fix $`d=2`$ for every description. Alternatively set $`d=\max(2,m)`$ to make the first possible failure grow with the description. In either version, a single sentence serves every bound. The table has $m$ names even when the only structure tested has two vertices. The variable count grows with $m$. This is a fragment of the full inspector, with no claim about two-head evaluation or a fixed variable cap.

## Verification

[Guard.lean](Guard.lean) checks the semantic reduction. `clauses_iff` translates local equality patterns with possibly repeated positions to one Boolean map. `first_failure` covers arbitrary bounds and all edge relations on a finite carrier. Orders use distinct natural ranks. The accepting witness uses the identity ranking and the rejecting one uses `swap`. The path test in `Holds` states cardinality, existence of a path enumeration, and a source edge separately. These coincide with the displayed first-order guard because a directed path of size at least two has exactly one source edge. The finite text expansion and this identification are hand arguments. Neither circuit lower bounds nor cost analysis are formalized here.

From the repository root, with the pinned Lean 4.19.0 executable on the path, run

```sh
cd lean
lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry/Guard.lean
```

Both declarations print exactly `[propext, Classical.choice, Quot.sound]`. No external Lean library is needed. The template construction uses the standard homomorphism query and an order flag. Priority for this particular bounded formulation is open.
