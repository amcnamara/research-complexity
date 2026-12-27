# How accurately must the first accepted length be located?

CLOCK · [clock and endpoint](../../../../../../OBLIGATIONS.md) · candidate for independent review

**An upper bound on the first hit suffices for transferring inspectors. It does not force a compiler preserving every inclusive answer at a common charged oracle. The ordinary compiler implication remains open.** An ordinary counterexample would already imply $`\mathrm P\ne\mathrm{NP}`$.

## The three requirements

Use [the specified blank machines and promised binary two-head verifiers](inspection.md#conventions). A compiler fixes the verifier and a strictly increasing unary polynomial-time map $F$ before the bound is known. It must preserve emptiness. Require the unit squared-logarithmic head gap on every input, with both markers, malformed prefixes, rejections and terminal moves charged.

For a nonempty source let $t$ be its first accepting time, $a$ the first word length and $`q=\min\{n:F(n)\ge a\}`$. The minimum exists by strict increase.

| Compiler | Requirement on a nonempty source |
|---|---|
| Weak $W$ | $`a\le F(t)`$, equivalently $`q\le t`$ |
| Inclusive $B$ | $q=t$, so every query through $`F(n)`$ gives the correct answer through $n$ |
| Exact spectra | The entire set of accepted lengths equals the image of all accepting times |

These are existence statements over **all** fixed sources. A single bad choice of map cannot separate the first two. At zero the two conditions already agree for that source. No information on later hits follows from $q=t$.

## Ordinary consequence

Let $U$ be existence of an unrestricted deterministic through-bound inspector and $P$ existence of the promised verifier inspector, each a single algorithm polynomial per description. The [two simulations](inspection.md) give

```math
 U\ \Longrightarrow\ B\ \Longrightarrow\ W,\qquad
 U\ \Longleftrightarrow\ (P\land W)\ \Longleftrightarrow\ (P\land B).
```

After a positive translated reply one can search to the first accepting time and correct any overshoot. This costs a finite constant on each nonempty description. An empty description never enters the search. A map that has to produce the query gets no such reply in advance. If $U$ itself is available, the caller can instead test the original horizon and jump at the first hit to the size of a verifier using exponential padding. Even that output has finite cost for the fixed nonempty machine. This last implication uses the per-description convention without a supplied polynomial majorant on the map.

By [Chen and Flum, Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) and [their bounded semantics, Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), a weak compiler would already put promised inspection at the ordinary endpoint of p-optimality and bounded order invariance. A compiler does not itself decide the translated questions.

## Sharp test of the implication

For $`L(t)=\lceil\log_2(t+2)\rceil`$ and a fixed unary polynomial-time precision function $h$, strengthen $W$ to $`W_h`$ by requiring

```math
 t-q\le \left\lfloor(t+1)2^{-b(L(t))}\right\rfloor,\qquad
 b(j)=\min(j,h(j)),\qquad g(x)=\max_{1\le j\le x} b(j).
```

Then

```math
 \left[\text{at every common charged oracle }A,\quad W_h^A\Rightarrow B^A\right] \quad\Longleftrightarrow\quad g(x)=\Omega(x).
```

* **Sufficiency also holds ordinarily.** Choose a [new exact blank schedule](precision.md) at binary lengths with enough precision. Even the earliest allowed positive query for a hit falls after the preceding scheduled time. The resulting bound is polynomial including the entire unary output. It works when good lengths occur intermittently.
* **If the growth condition fails**, [one recursive oracle](oracle.md) for that $h$ supplies a hidden odd-parity row certifying leading bits of the first time. A fixed verifier can check a guessed row. Each nonempty source has a single accepted length $`a=P_M(q)`$ with $`t\le a\le P_M(t)`$ and an explicit literal polynomial map $`F=P_M`$. The same oracle [defeats every inclusive compiler](diagonal.md). Deterministic trials cannot see the changes. Too few short labels are observable by the verifier to distinguish all first times. Repeated trials on one empty column per indefinitely slow program avoid assuming any computable exponent.

In particular take $`h(j)=0`$ for the assignment. Even $`h(j)=\lfloor\sqrt j\rfloor`$ gives the obstruction with relative error tending to zero. Each instance of the negative theorem uses one oracle shared by compiler, caller, verifier, machines and inspectors, with all question writes charged and the verifier's pending question tape separately subject to the same cell cap. There is no ordinary oracle access assumption. At the separating oracle $W$ holds while $B$, $U$ and $P$ fail.

The [earlier through-bound experiment](../logic-clock-recoding/first.md) is a different oracle. It grants deterministic access to long answers, so the caller can calibrate its jump. It separates $B$ from exact spectra. The present separation omits that service. Neither experiment is an ordinary lower bound.

## Disposition

[Checks](checks.md) give the three Lean files, two finite replays and their premises. [Sources](sources.md) record the earlier grants, edition and search limits. The machine constructions and infinite fixing are hand arguments. Priority and independent verification are open.

Retain the ordinary implication as the first unresolved question. An affirmative transfer from $W$ alone must use something beyond the properties preserved by this charged interface. For review, first test whether future activations can alter earlier labels, then whether a deterministic program can exploit a huge but fixed setup cost on the column on which it is tested.
