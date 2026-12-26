import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Residual recursion in the fixed-threshold construction. Sites are ordered
cyclically, written starting at the residual. q is a proxy for design. f below
can be ANY assignment on the same sites, including a coordinate indicator. -/

namespace PoolRef

variable {α : Type}

noncomputable def mass (q : α → ℝ) (l : List α) : ℝ :=
  (l.map q).sum

@[simp] theorem empty (q : α → ℝ) : mass q [] = 0 := by simp [mass]
@[simp] theorem cons (q : α → ℝ) (x : α) (l : List α) :
    mass q (x :: l) = q x + mass q l := by simp [mass]
@[simp] theorem cat (q : α → ℝ) (l r : List α) :
    mass q (l ++ r) = mass q l + mass q r := by simp [mass]

theorem nonneg {q : α → ℝ} (hq : ∀ i, 0 ≤ q i) (l : List α) :
    0 ≤ mass q l := by
  induction l with
  | nil => simp
  | cons x l ih => rw [cons]; exact add_nonneg (hq x) ih

/-- Cut from below with error at most two. -/
theorem under {q : α → ℝ} (hq : ∀ i, q i ≤ 2)
    (l : List α) (a : ℝ) (ha : 0 ≤ a) (hl : a ≤ mass q l) :
    ∃ l₁ l₂, l = l₁ ++ l₂ ∧ a - 2 ≤ mass q l₁ ∧ mass q l₁ ≤ a := by
  induction l generalizing a with
  | nil =>
    rw [empty] at hl
    exact ⟨[], [], rfl, by rw [empty]; linarith, by rw [empty]; exact ha⟩
  | cons x l ih =>
    rw [cons] at hl
    by_cases hx : q x ≤ a
    · obtain ⟨u, v, e, lo, hi⟩ := ih (a - q x) (by linarith) (by linarith)
      exact ⟨x :: u, v, by simp [e], by rw [cons]; linarith, by rw [cons]; linarith⟩
    · exact ⟨[], x :: l, rfl, by rw [empty]; linarith [hq x], by rw [empty]; exact ha⟩

/-- Cut from above with error at most two. -/
theorem over {q : α → ℝ} (hq : ∀ i, q i ≤ 2)
    (l : List α) (a : ℝ) (ha : 0 < a) (hl : a ≤ mass q l) :
    ∃ l₁ l₂, l = l₁ ++ l₂ ∧ a ≤ mass q l₁ ∧ mass q l₁ ≤ a + 2 := by
  induction l generalizing a with
  | nil => rw [empty] at hl; linarith
  | cons x l ih =>
    rw [cons] at hl
    by_cases hx : q x < a
    · obtain ⟨u, v, e, lo, hi⟩ := ih (a - q x) (by linarith) (by linarith)
      exact ⟨x :: u, v, by simp [e], by rw [cons]; linarith, by rw [cons]; linarith⟩
    · refine ⟨[x], l, rfl, ?_, ?_⟩
      · rw [cons, empty]; linarith
      · rw [cons, empty]; linarith [hq x]

def good (q : α → ℝ) (h : ℝ) (l : List α) : Prop :=
  h - 4 ≤ mass q l ∧ mass q l ≤ h + 2

abbrev Row (α : Type) := List α × List α × List α

/-- At each level the three masks are R+B, C+B, D. An empty D denotes
no query. The new order rotates the peeled initial block D to the end. -/
inductive Chain (q : α → ℝ) (h : ℝ) :
    ℕ → List α → List α → List (Row α) → List α → Prop
  | stop (r o : List α) : Chain q h 0 r o [] r
  | step {r o c b t d r' last : List α} {rows : List (Row α)} {j : ℕ}
      (layout : o = c ++ (b ++ t)) (peel : r ++ c = d ++ r')
      (plus : good q h (r ++ b)) (minus : good q h (c ++ b))
      (block : d = [] ∨ good q h d) (small : mass q r' < h)
      (tail : Chain q h j r' (b ++ t ++ d) rows last) :
      Chain q h (j+1) r o ((r ++ b, c ++ b, d) :: rows) last

/-- Any residual below threshold can be expanded to any depth. Every site
has proxy mass at most two. All the reference material comes from o. -/
theorem build {q : α → ℝ} {h : ℝ} (hq : ∀ i, 0 ≤ q i) (cap : ∀ i, q i ≤ 2)
    (hh : 0 < h) (j : ℕ) (r o : List α)
    (small : mass q r < h) (total : 8*h ≤ mass q r + mass q o) :
    ∃ rows last, Chain q h j r o rows last := by
  induction j generalizing r o with
  | zero => exact ⟨[], r, Chain.stop r o⟩
  | succ j ih =>
    obtain ⟨c, u, ho, clo, chi⟩ := under cap o (mass q r) (nonneg hq r) (by linarith)
    rw [ho, cat] at total
    obtain ⟨b, t, hu, blo, bhi⟩ := under cap u (h - mass q r) (by linarith) (by linarith)
    subst u
    rw [cat] at total
    have peel : ∃ d r', r ++ c = d ++ r' ∧ (d = [] ∨ good q h d) ∧ mass q r' < h := by
      by_cases cross : h ≤ mass q (r ++ c)
      · obtain ⟨d, v, he, lo, hi⟩ := over cap (r ++ c) h hh cross
        have E := congrArg (mass q) he
        rw [cat, cat] at E
        exact ⟨d, v, he, Or.inr ⟨by linarith, hi⟩, by linarith⟩
      · exact ⟨[], r ++ c, rfl, Or.inl rfl, lt_of_not_ge cross⟩
    obtain ⟨d, v, he, gd, vs⟩ := peel
    have E := congrArg (mass q) he
    rw [cat, cat] at E
    have nextTotal : 8*h ≤ mass q v + mass q (b ++ t ++ d) := by
      rw [cat, cat]
      linarith
    obtain ⟨rows, last, chain⟩ := ih v (b ++ t ++ d) vs nextTotal
    refine ⟨_, last, Chain.step ho he ?_ ?_ gd vs chain⟩
    · unfold good
      rw [cat]
      constructor <;> linarith
    · unfold good
      rw [cat]
      constructor <;> linarith

/-- Sum the unscaled measurements recursively, omitting the last residual. -/
noncomputable def readout (f : α → ℝ) : List (Row α) → ℝ
  | [] => 0
  | (a,b,d) :: rest => (mass f a - mass f b + mass f d + readout f rest) / 2

noncomputable def budget : List (Row α) → ℝ
  | [] => 0
  | _ :: rest => (3 + budget rest) / 2

/-- Exactness for every true site vector despite the use of proxies.
The same decomposition works in every coordinate. -/
theorem account {q : α → ℝ} {h : ℝ} {j : ℕ} {r o last : List α}
    {rows : List (Row α)} (cert : Chain q h j r o rows last) (f : α → ℝ) :
    rows.length = j ∧ budget rows ≤ 3 ∧
      mass f r = readout f rows + mass f last / (2:ℝ)^j := by
  induction cert with
  | stop r o => simp [budget, readout]
  | @step r o c b t d v last rows j layout peel plus minus block small tail ih =>
    refine ⟨by simp [ih.1], ?_, ?_⟩
    · rw [budget]
      linarith [ih.2.1]
    · have E := congrArg (mass f) peel
      rw [cat, cat] at E
      rw [readout, cat, cat, pow_succ, ← div_div]
      linarith [ih.2.2]

/-- A prefix P followed by the rest O, with leading full blocks
peeled before the residual chain. -/
inductive Plan (q : α → ℝ) (h : ℝ) (j : ℕ) :
    List α → List α → List (List α) → List (Row α) → List α → Prop
  | partialPool {p o rows last} (small : mass q p < h)
      (tail : Chain q h j p o rows last) : Plan q h j p o [] rows last
  | fullPool {a p o blocks rows last}
      (lo : h ≤ mass q a) (hi : mass q a ≤ h + 2)
      (tail : Plan q h j p (o ++ a) blocks rows last) :
      Plan q h j (a ++ p) o (a :: blocks) rows last

theorem assemble {q : α → ℝ} {h : ℝ} (hq : ∀ i, 0 ≤ q i) (cap : ∀ i, q i ≤ 2)
    (hh : 0 < h) (j : ℕ) (p o : List α) (total : 8*h ≤ mass q p + mass q o) :
    ∃ blocks rows last, Plan q h j p o blocks rows last := by
  obtain ⟨fuel, bound⟩ := exists_nat_gt (mass q p / h)
  rw [div_lt_iff₀ hh] at bound
  induction fuel generalizing p o with
  | zero =>
    simp only [Nat.cast_zero, zero_mul] at bound
    linarith [nonneg hq p]
  | succ n ih =>
    by_cases short : mass q p < h
    · obtain ⟨rows, last, tail⟩ := build hq cap hh j p o short total
      exact ⟨[], rows, last, Plan.partialPool short tail⟩
    · obtain ⟨a, r, eq, lo, hi⟩ := over cap p h hh (le_of_not_gt short)
      subst p
      rw [cat, Nat.cast_succ] at bound
      rw [cat] at total
      obtain ⟨blocks, rows, last, tail⟩ :=
        ih r (o ++ a) (by rw [cat]; linarith) (by linarith)
      exact ⟨a :: blocks, rows, last, Plan.fullPool lo hi tail⟩

/-- Each block gives one term. Each row gives at most three terms.
budget is the sum of the absolute coefficient allowances for the rows.
The unobserved residual has coefficient 2^(-j). -/
theorem decomposition {q : α → ℝ} {h : ℝ} {j : ℕ} {p o last : List α}
    {blocks : List (List α)} {rows : List (Row α)} (hq : ∀ i, 0 ≤ q i)
    (hh : 0 < h) (cert : Plan q h j p o blocks rows last) (f : α → ℝ) :
    rows.length = j ∧ (blocks.length : ℝ) ≤ mass q p / h ∧
      (blocks.length : ℝ) + budget rows ≤ mass q p / h + 3 ∧
      mass f p = (blocks.map (mass f)).sum + readout f rows + mass f last / (2:ℝ)^j := by
  induction cert with
  | @partialPool p o rows last small tail =>
    obtain ⟨len, bill, value⟩ := account tail f
    have z := div_nonneg (nonneg hq p) hh.le
    simp only [List.length_nil, Nat.cast_zero, zero_add, List.map_nil, List.sum_nil]
    exact ⟨len, z, by linarith, value⟩
  | @fullPool a p o blocks rows last lo hi tail ih =>
    obtain ⟨len, count, bill, value⟩ := ih
    have za : 1 ≤ mass q a / h := (le_div_iff₀ hh).mpr (by simpa using lo)
    rw [List.length_cons, Nat.cast_succ, cat, add_div, cat, List.map_cons,
      List.sum_cons]
    exact ⟨len, by linarith, by linarith, by linarith⟩

#print axioms build
#print axioms account
#print axioms assemble
#print axioms decomposition
end PoolRef
