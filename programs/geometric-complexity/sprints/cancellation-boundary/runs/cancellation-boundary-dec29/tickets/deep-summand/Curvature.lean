import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Card

namespace DeepSummand

/-- If the linear price selects an integer parabola vertex,
    another index ties only at that vertex. -/
theorem vertex (j i : ℝ) :
    2*j*i - i^2 ≤ j^2 ∧ (2*j*i - i^2 = j^2 ↔ i = j) := by
  constructor
  · nlinarith [sq_nonneg (i-j)]
  · constructor
    · intro h
      have hh : (i-j)^2 = 0 := by nlinarith
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp hh)
    · rintro rfl
      ring

/-- A convex correction, sampled errors and an arbitrary center. -/
theorem margin (s e j a b c u v w : ℝ) (he : 2*e < s)
    (hc : 2*b ≤ a+c)
    (hl : |u - (s*(j-1)^2+a)| ≤ e)
    (hm : |v - (s*j^2+b)| ≤ e)
    (hr : |w - (s*(j+1)^2+c)| ≤ e) :
    2*v < u+w := by
  linarith [(abs_le.mp hl).1, (abs_le.mp hm).2, (abs_le.mp hr).1]

/-- Each nonaffine triple needs a distinct interior breakpoint.
    The hypothesis 'missing' is the affine interval property. -/
theorem manyBreaks {n k : ℕ} (value : ℕ → ℝ) (knots : Fin k → ℝ)
    (curved : ∀ j : Fin n, 2 * value (2*j.val+1) <
      value (2*j.val) + value (2*j.val+2))
    (missing : ∀ j : Fin n, (¬ ∃ i, 2*(j.val : ℝ) < knots i ∧
      knots i < 2*(j.val : ℝ)+2) →
      2 * value (2*j.val+1) = value (2*j.val) + value (2*j.val+2)) :
    n ≤ k := by
  have existsKnot : ∀ j : Fin n, ∃ i, 2*(j.val : ℝ) < knots i ∧
      knots i < 2*(j.val : ℝ)+2 := by
    intro j
    by_contra h
    exact (ne_of_lt (curved j)) (missing j h)
  choose pick hp using existsKnot
  have order : ∀ i j : Fin n, i < j → knots (pick i) < knots (pick j) := by
    intro i j h
    have hh : (i.val : ℝ) + 1 ≤ j.val := by
      exact_mod_cast (show i.val + 1 ≤ j.val from h)
    linarith [(hp i).2, (hp j).1]
  have injects : Function.Injective pick := by
    intro i j h
    rcases lt_trichotomy i.val j.val with hij | hij | hij
    · exact ((ne_of_lt (order i j hij)) (congrArg knots h)).elim
    · exact Fin.ext hij
    · exact ((ne_of_lt (order j i hij)) (congrArg knots h.symm)).elim
  simpa using Fintype.card_le_of_injective pick injects

#print axioms vertex
#print axioms margin
#print axioms manyBreaks

end DeepSummand
