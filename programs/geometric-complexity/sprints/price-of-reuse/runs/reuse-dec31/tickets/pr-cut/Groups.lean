import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GroupedAtoms

/-- Ternary coordinates closer than a third to (u/2,u) must both vanish. -/
theorem closePair (a b u : ℝ)
    (ha : a = -1 ∨ a = 0 ∨ a = 1) (hb : b = -1 ∨ b = 0 ∨ b = 1)
    (a₁ : a-u/2 < 1/3) (a₂ : u/2-a < 1/3)
    (b₁ : b-u < 1/3) (b₂ : u-b < 1/3) :
    a = 0 ∧ b = 0 := by
  rcases ha with h | h | h <;> rcases hb with h' | h' | h' <;>
    constructor <;> linarith

/-- The uncharged common helper cannot carry an arbitrarily large length
at bounded charged length. Here D bounds the approximate target norm. -/
theorem force (δ D helper total e : ℝ) (hδ : 0 ≤ δ)
    (free : helper ≤ D + total) (small : δ*D ≤ 1/24)
    (near : e ≤ δ*(helper+total)) (far : 1/12 ≤ e) :
    1/48 ≤ δ*total := by
  linarith [mul_le_mul_of_nonneg_left free hδ]

/-- Centered perturbations with bounded deviation preserve each split slack. -/
theorem split (T z a f : ℝ) (ht : 0 ≤ T) (hz : 0 ≤ z)
    (ha : 0 ≤ a) (hf : -2 ≤ f) :
    0 ≤ T*z + a + T*z/2*f := by
  linarith [mul_nonneg (mul_nonneg ht hz) (show 0 ≤ 2+f by linarith)]

/-- A capacity-independent scale factor cancels on a group average. -/
theorem cancellation (A M w D : ℝ) (hM : M ≠ 0) (hA : A ≠ 0) :
    (M*w/A)*(A*D/M) = w*D := by
  rw [div_mul_div_comm, div_eq_iff (mul_ne_zero hA hM)]
  ring

#print axioms closePair
#print axioms force
#print axioms split
#print axioms cancellation
end GroupedAtoms
