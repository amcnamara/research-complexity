import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

namespace RotationColors

/-- If all paths reuse known values at every coordinate and each
    coordinate has at most r values, the path count is at most r^d.
    The code for each coordinate only needs to be injective on used values. -/
theorem reuse {Path Val : Type*} [Fintype Path] {r d : ℕ}
    (value : Path → Fin d → Val) (hv : Function.Injective value)
    (code : Fin d → Val → Fin r)
    (hc : ∀ i x y, code i (value x i) = code i (value y i) → value x i = value y i) :
    Fintype.card Path ≤ r^d := by
  let f : Path → Fin d → Fin r := fun x i => code i (value x i)
  have h : Function.Injective f := by
    intro x y eq
    apply hv
    funext i
    exact hc i x y (congrFun eq i)
  simpa only [Fintype.card_fun, Fintype.card_fin] using Fintype.card_le_of_injective f h

theorem squareCost (count eps peak : ℝ)
    (h : count ≤ peak) (hh : count = 1 + eps) (he : 0 ≤ eps) :
    count^2 ≤ 1 + (peak+1)*eps := by
  rw [hh] at h ⊢
  nlinarith [mul_le_mul_of_nonneg_right h he]

/-- A path in the other experiment has zero true term. -/
theorem wrongCost (count peak : ℝ)
    (h : count ≤ peak) (he : 0 ≤ count) :
    count^2 ≤ peak*count := by
  rw [sq]
  exact mul_le_mul_of_nonneg_right h he

/-- For s fresh choices out of d inputs, the exponent of Q in the
    expected count, multiplied by d, is nonpositive. -/
theorem loss (s d : ℝ) (h : s ≤ d) :
    (10*s-4)*d - (10*d-4)*s ≤ 0 := by
  linarith

#print axioms reuse
#print axioms squareCost
#print axioms wrongCost
#print axioms loss
end RotationColors
