import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Corner

-- Exact slice of a mixture with the unit cube. A point of the slice
-- is understood in coordinates measured from the upper cube corner.
theorem slice {I : Type} (K : (I → ℝ) → Prop)
    (down : ∀ y z, K y → (∀ i, 0 ≤ z i) → (∀ i, z i ≤ y i) → K z)
    (δ : ℝ) (pos : 0 < δ) (top : δ ≤ 1)
    (z : I → ℝ) (hz : ∀ i, 0 ≤ z i) :
    K z ↔ ∃ x y : I → ℝ, (∀ i, 0 ≤ x i ∧ x i ≤ 1) ∧ K y ∧
      ∀ i, (1-δ)+δ*z i = (1-δ)*x i+δ*y i := by
  constructor
  · intro h
    exact ⟨fun _ => 1, z, fun _ => ⟨zero_le_one, le_rfl⟩, h, fun i => by ring⟩
  · rintro ⟨x, y, hx, hy, eq⟩
    refine down y z hy hz ?_
    intro i
    have h := mul_nonneg (sub_nonneg.mpr top) (sub_nonneg.mpr (hx i).2)
    exact le_of_mul_le_mul_left (by linarith [eq i] : δ*z i ≤ δ*y i) pos

-- Any positive weight on a repair gives a strictly positive mixed
-- deficit at a bad contact. The first point can be arbitrary.
theorem retain (δ a b : ℝ) (pos : 0 < δ) (top : δ ≤ 1)
    (p : 0 ≤ a) (r : 0 < b) : 0 < (1-δ)*a+δ*b :=
  add_pos_of_nonneg_of_pos (mul_nonneg (sub_nonneg.mpr top) p)
    (mul_pos pos r)

#print axioms slice
#print axioms retain
end Corner
