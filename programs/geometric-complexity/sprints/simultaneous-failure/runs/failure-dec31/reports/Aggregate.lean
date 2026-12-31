import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Checks for the simultaneous aggregate obstruction. -/

namespace AggregateLoss
open Module LinearMap

/-- The column identity for one signed monomial. -/
theorem correction (a z b w : ℝ) :
    w * z * b + a * (1 - z) * (4 + w * b) +
      (1 - a) * z * (4 - w * b) =
    w * a * b + 4 * (a * (1 - z) + (1 - a) * z) := by ring

/-- Both orientations have the same mixed difference. -/
theorem orientations (p q x y c : ℝ) :
    ((1-p)*(4+c*x) - (1-p)*(4+c*y) - (1-q)*(4+c*x) + (1-q)*(4+c*y) =
      -c*(p-q)*(x-y)) ∧
    (p*(4-c*x) - p*(4-c*y) - q*(4-c*x) + q*(4-c*y) =
      -c*(p-q)*(x-y)) := by constructor <;> ring

/-- Test one active multiplier at a hit and at the empty word. -/
theorem anchor (u h c : ℝ) (hh : 0 ≤ h) (hc : 0 ≤ c)
    (hit : h+c=0) (empty : 2*u+h+c=2) : u=1 ∧ h=0 ∧ c=0 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- The two corner values force the two coefficients at each feature. -/
theorem coefficients (a p q : ℝ) (empty : a=p) (full : a=1-q) :
    p = a ∧ q = 1-a := by constructor <;> linarith

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
  [FiniteDimensional ℝ W]

private theorem add_bound (f g : V →ₗ[ℝ] W) :
    finrank ℝ (range (f + g)) ≤ finrank ℝ (range f) + finrank ℝ (range g) := by
  apply le_trans _ (Submodule.finrank_add_le_finrank_add_finrank (range f) (range g))
  apply Submodule.finrank_mono
  rintro _ ⟨x, rfl⟩
  exact Submodule.mem_sup.mpr ⟨f x, ⟨x, rfl⟩, g x, ⟨x, rfl⟩, rfl⟩

/-- After matching the common coefficients on a basis of non-anchor rows.
    The signs are absorbed in the aggregate and the individual error terms. -/
theorem charge (anchorMap axes common individual aggregate : V →ₗ[ℝ] W)
    (D r l e : ℕ) (hd : D ≤ finrank ℝ (range anchorMap))
    (hr : finrank ℝ (range axes) ≤ r)
    (hl : finrank ℝ (range common) ≤ l)
    (he : finrank ℝ (range individual) ≤ e)
    (eq : anchorMap = axes + common + individual + aggregate) :
    D ≤ r + l + e + finrank ℝ (range aggregate) := by
  rw [eq] at hd
  have a := add_bound axes common
  have b := add_bound (axes + common) individual
  have c := add_bound (axes + common + individual) aggregate
  omega

#print axioms AggregateLoss.correction
#print axioms AggregateLoss.orientations
#print axioms AggregateLoss.anchor
#print axioms AggregateLoss.coefficients
#print axioms AggregateLoss.charge

end AggregateLoss
