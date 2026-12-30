import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.Subsingleton

namespace AlignedColumns

/-- On any common set of orders, if the sum of a gate's two slots
vanishes off the matched blocks, each slot can contribute to at most
one matched block.  The slots are disjoint on the forward side only. -/
theorem oneColumn {A J : Type*} (u u' v v' : A → J → ℝ)
    (disjoint : ∀ a j, u a j ≠ 0 → u' a j = 0)
    (off : ∀ a b j k, j ≠ k →
      v b k * u a j + v' b k * u' a j = 0) :
    {j | ∃ a b, v b j * u a j ≠ 0}.Subsingleton := by
  rintro j ⟨a, b, hj⟩ k ⟨c, d, hk⟩
  by_contra hne
  have hu : u a j ≠ 0 := fun h => hj (by rw [h, mul_zero])
  have hv : v d k ≠ 0 := fun h => hk (by rw [h, zero_mul])
  have hx := off a d j k hne
  rw [disjoint a j hu, mul_zero, add_zero] at hx
  exact mul_ne_zero hv hu hx

#print axioms oneColumn
end AlignedColumns
