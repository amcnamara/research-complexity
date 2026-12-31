import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Compatible

theorem merge (x y : ℝ) (h : (0 ≤ x ∧ 0 ≤ y) ∨ (x ≤ 0 ∧ y ≤ 0)) :
    max (x+y) 0 = max x 0 + max y 0 ∧ (x + y = 0 ↔ x = 0 ∧ y = 0) := by
  constructor
  · rcases h with ⟨hx,hy⟩ | ⟨hx,hy⟩
    · rw [max_eq_left hx, max_eq_left hy, max_eq_left (add_nonneg hx hy)]
    · rw [max_eq_right hx, max_eq_right hy,
        max_eq_right (add_nonpos hx hy), add_zero]
  · constructor
    · intro he
      rcases h with ⟨hx,hy⟩ | ⟨hx,hy⟩ <;> constructor <;> linarith
    · rintro ⟨rfl,rfl⟩
      simp

/-- Average over sign assignments, counting one chosen witness per gate. -/
theorem pack {ι ω : Type*} (gates : Finset ι) (assignments : Finset ω)
    (hit : ι → ω → ℕ) (cost : ω → ℕ) (best : ℕ)
    (available : ∀ a ∈ assignments, (∑ i ∈ gates, hit i a) ≤ cost a)
    (bounded : ∀ a ∈ assignments, cost a ≤ best) :
    (∑ i ∈ gates, ∑ a ∈ assignments, hit i a) ≤ assignments.card * best := by
  rw [Finset.sum_comm]
  calc
    _ ≤ ∑ _a ∈ assignments, best :=
      Finset.sum_le_sum fun a ha => (available a ha).trans (bounded a ha)
    _ = _ := by simp

#print axioms merge
#print axioms pack
end Compatible
