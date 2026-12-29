# A relative counterexample with easy ordinary separators

The [position theorem](cover.md) in the original model is an equivalence with a circuit containment. Here is a counterexample to a relativizing template conversion. **This changes the model.** Allow a common Boolean oracle $O$ at all stages, including in the printed dynamics. There is one such oracle for which

1. all promised colours, even under the agreement promise, have ordinary polynomial-size oracle circuits,
2. neither of the two final-position templates has polynomial-size oracle circuits, even if every input pin is centrally visible and polynomially many adaptive colour calls are allowed.

The adverse prints have exactly one nonzero endpoint, its colour is a specified print pin, both colours occur, and the obstruction uses only the genuine path. This separates the tasks even with unbounded sharing and no cut restriction on the position circuit. It leaves open the crossing cost of arbitrary separators.

## Exact model change

Keep all ordinary rows of locality two. Allow in addition a lookup row returning $`O(0u)`$ with optional inversion, where $u$ is an explicitly listed tuple of signed vertex coordinates. Charge every name and sign. For example, use one type bit per row and reserve up to $m$ additional names **in total** over the pair, with fixed-width offsets and lengths and zero padding. This format has $`N=\Theta(m\log m)`$. These special rows can read many coordinates. Calling circuits have fan-in-two Boolean gates and oracle gates on arbitrary strings. Charge all gates, all address wires and every print bit. Thus their descriptions have polynomial length whenever their physical size is polynomial. The same oracle is used for every query and length.

We use the following language on $n$-bit inputs.

```math
  A^O(x)=\bigoplus_{z\in\{0,1\}^n}O(0xz).
```

It suffices to print the [delayed paths](paths.md) for tuples of this one language. Take $`T=2^n`$ and on the step indexed by $z$ XOR the $n$ lookup values, one for each input, into the corresponding bits of a workspace. Reverse in reverse order. All steps are permutations even on dirty data. The trace construction allows these gates unchanged except for the printed shifts of input and output signs. All re-evaluations of such a gate are lookup rows. Every other update, including primary selection, activity and the triple tests, is still of locality at most two. The shift at the origin costs polynomial oracle work. The number of listed names across all lookup rows before copying is at most the square of the core width up to a constant factor (each map has at most that many rows times its address length). Increase the copy count, for instance to four times the core width squared, to meet the format. No pulse copy is a lookup. All prefix, stretch and uniqueness properties still hold.

The list proof uses only polynomial oracle circuitry on these data, so either template would place $`A^O`$ in $`\mathsf{P}^O/\mathrm{poly}`$. A reduction allowed legal colour queries can simply substitute a polynomial implementation. A procedure required to work for **all** completions on illegal queries must work with that implementation too.

## Providing a cheap completion

Choose the oracle bits on nonempty strings starting with zero independently and fairly. On strings starting with one store a padded circuit satisfiability predicate. Use a self-delimiting code for a Boolean circuit with witness inputs and with oracle gates. Charge all witness and address positions explicitly in its code length $s$. Require total query length at least $`(s+2)^2`$, with only zero padding after the code. Reject malformed strings and the empty string. Every internal oracle call has length at most $s$, so this defines a unique oracle from the free bits by induction on length.

For any print, testing whether some nonzero red endpoint exists has a polynomial-size oracle verification circuit with the endpoint as witness. Check encoding, first bit, exclusion of zero and both mutuality equations, requiring exactly one equation to hold. A single padded query now computes that existential predicate. The result is correct on every promised input, and a permissible completion everywhere else. All printed-parameter substitution, zero padding and wiring take polynomial size. This same construction even gives $`\mathsf{P}^O=\mathsf{NP}^O`$ by unrolling polynomially bounded verifiers.

## Keeping the vector hard against advice

This is a nonuniform counting argument with the low-depth expansion used in [Aaronson, Ingram and Kretschmer, Lemma 35](https://arxiv.org/pdf/2111.10409#page=28). The random parity precedent is [Cai, JCSS 1989](https://www.sciencedirect.com/science/article/pii/0022000089900330). We give the extra simultaneous estimate since a uniform separation alone would not exclude the circuits at issue.

Fix a positive constant integer $d$ and a particular circuit description of length at most $`n^d`$. Freeze every free oracle bit except those on $`0xz`$ with $`|x|=|z|=n`$. **Do not** freeze the satisfiability part. On each fixed input the circuit output is a function of this free layer expressible by unbounded fan-in AND, OR and NOT of depth $`O_d(1)`$ and size $`2^{\mathrm{poly}_d(n)}`$.

Indeed, enumerate all gate values in an accepting evaluation, checking the ordinary gates by constants. In each term the oracle addresses are completely fixed, so only literals of particular oracle answers remain. For a satisfiability query do the same with all possible witnesses and evaluations, taking a disjunction of their consistency tests. Negated tests can use the dual formula. Each recursion into an encoded circuit reduces the maximum address length from $l$ to at most $`\sqrt l`$. Below $`2n+1`$ the answer is independent of the layer. There are only $`O(1+\log d)`$ such reductions from $`n^d`$, and each expansion level costs a factor at most $`2^{\mathrm{poly}_d(n)}`$. In particular arbitrarily adaptive oracle gates within a single evaluation do not require one depth layer per gate.

Take $`r=n^{d+2}`$ distinct fixed inputs, possible for large $n$. For each let $`v_i`$ equal $+1$ for a correct circuit answer and $`-1`$ otherwise. For every nonempty $`I\subseteq\{1,\ldots,r\}`$, the XOR of the circuit predictions on $I$ also has the preceding depth and size bounds. Use an outer truth table of size $`O(r2^r)`$. Condition further on all rows outside $I$. The true XOR is parity of $`|I|2^n`$ independent bits. By [Håstad, Corollary 3.2, p. 1702](https://people.kth.se/~johanh/paritycorr.pdf#page=4), for depth $D$ and size $S$ the absolute correlation with parity on $v$ fair bits is at most $`2^{-c_D v/(\log S)^{D-1}}`$ for a constant $`c_D\gt0`$. Use size at least two, padding and moving NOT gates to inputs as needed. Thus uniformly over these conditionings,

```math
 \left|\mathbb E\prod_{i\in I}v_i\right|
 \le 2^{-2^n/\mathrm{poly}_d(n)}.
```

Averaging back and expanding the product gives

```math
 \Pr[\text{correct on all }r]
 =2^{-r}\mathbb E\prod_{i=1}^r(1+v_i)
 \le 2^{-r}+2^{-2^n/\mathrm{poly}_d(n)}.
```

There are fewer than $`2^{n^d+1}`$ descriptions. Even after multiplying by this number the bound is summable over sufficiently large $n$. The probability of any such success beyond a length cutoff tends to zero with the cutoff. Intersect the resulting probability-one events for all positive integers $d$. Some fixed oracle therefore has $`A^O\notin\mathsf{P}^O/\mathrm{poly}`$, as required. This union bound allows advice chosen after the oracle is fixed.

The possibility of a relative obstruction is related to the efficient communication separations of [Harsha et al., Theorem 3.16](https://www.tcs.tifr.res.in/~prahladh/papers/HIKNV/HIKNV2007.pdf#page=14). Here the hard output is a member of a specified family of **position tasks**. The oracle construction gives no lower bound for recovering just the forced colour at the target cut. In particular the base lookups cannot be silently substituted for ordinary two-input tables in that question.
