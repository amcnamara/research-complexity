import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceToggle

open Module

variable {X Y : Type*} [AddCommGroup X] [Module ℝ X]
    [AddCommGroup Y] [Module ℝ Y]

/-- The errors at the two possible choices of a single incidence bit
cannot both have small rank when their difference has large rank. -/
theorem incompatible [FiniteDimensional ℝ Y] (u v w : X →ₗ[ℝ] Y) (e : ℕ)
    (change : ∀ x, u x - v x = w x)
    (big : 2*e < finrank ℝ (LinearMap.range w))
    (low : finrank ℝ (LinearMap.range u) ≤ e) :
    e < finrank ℝ (LinearMap.range v) := by
  have h : LinearMap.range w ≤ LinearMap.range u ⊔ LinearMap.range v := by
    rintro _ ⟨x, rfl⟩
    rw [← change, sub_eq_add_neg]
    exact Submodule.mem_sup.mpr ⟨_, ⟨x, rfl⟩, _, ⟨-x, map_neg v x⟩, rfl⟩
  have upper := (Submodule.finrank_mono h).trans
    (Submodule.finrank_add_le_finrank_add_finrank _ _)
  omega

/-- This implication holds for an arbitrary real linear recording
of the dependencies. Deleting a coordinate can preserve the image. -/
theorem delete (f : X →ₗ[ℝ] Y) (coord : X →ₗ[ℝ] ℝ) (x z : X)
    (kernel : f z = 0) (pivot : coord z ≠ 0) :
    ∃ y : X, coord y = 0 ∧ f y = f x := by
  refine ⟨x - (coord x / coord z) • z, ?_, ?_⟩
  · rw [map_sub, map_smul, smul_eq_mul, div_mul_cancel₀ _ pivot, sub_self]
  · rw [map_sub, map_smul, kernel, smul_zero, sub_zero]

/-- The word's two choices give one hit before the optional item. -/
theorem hit (x z : ℝ) : (1-x) + x*(1-z) + z*x = 1 := by ring

noncomputable def gap (m : ℝ) := 1 - m + m*(m-1)/2

/-- Mixed difference between the selector bit and the item bit on
every mask, without any premise on its other hits. -/
theorem mixed (m a x b : ℝ) :
    gap (m+a+b) - gap (m+a) - gap (m+x+b) + gap (m+x) = (a-x)*b := by
  unfold gap
  ring

/-- On the individually marked item columns, one toggle removes
precisely the vectors of the corresponding grid row. -/
theorem switch (z c v : ℝ) :
    (z-c) - (z-(c+v)) = v := by ring

/-- Tied columns annihilate every supported functional on their
difference, including after adding an invisible direction. -/
theorem annihilate (v : X →ₗ[ℝ] ℝ) (z x y h : X)
    (sectionEq : z = x-y+h) (l : v x = 0) (r : v y = 0) (hidden : v h = 0) :
    v z = 0 := by rw [sectionEq, map_add, map_sub, l, r, hidden, sub_zero, add_zero]

#print axioms incompatible
#print axioms delete
#print axioms hit
#print axioms mixed
#print axioms switch
#print axioms annihilate

end PriceToggle
