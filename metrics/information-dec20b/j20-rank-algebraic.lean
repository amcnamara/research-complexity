import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AlgebraicLeaves

/-- The two rank-dropping endpoints get strictly positive weights. -/
theorem weights (a b : ℝ) (ha : a < 0) (hb : 0 < b) :
    0 < b/(b-a) ∧ 0 < -a/(b-a) ∧ b/(b-a)+ -a/(b-a)=1 := by
  have h : 0 < b-a := by linarith
  refine ⟨div_pos hb h, div_pos (neg_pos.mpr ha) h, ?_⟩
  rw [← add_div, ← sub_eq_add_neg, div_self h.ne']

/-- Any fixed word is a linear test on the initial state, so the
    two endpoint laws reproduce it even for an incomplete block. -/
theorem splitWord (a b y h : ℝ) (ha : a < 0) (hb : 0 < b) :
    b/(b-a)*(y+a*h)+(-a)/(b-a)*(y+b*h)=y := by
  have hne : b-a ≠ 0 := by linarith
  field_simp
  ring

/-- Cesaro averaging kills a row in the image of I-A, coordinatewise. -/
theorem telescope (x : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ Finset.range n, (x i - x (i+1)) = x 0 - x n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    ring

/-- Non-orthogonal control, along the line containing two projections. -/
theorem nonOrthogonal (w t : ℝ) :
    let x := w+t
    let y := (1-w-t)/2
    (x+y)*y-y^2=(t-(-w))*(1-w-t)/2 := by
  dsimp
  ring

#print axioms weights
#print axioms splitWord
#print axioms telescope
#print axioms nonOrthogonal
end AlgebraicLeaves
