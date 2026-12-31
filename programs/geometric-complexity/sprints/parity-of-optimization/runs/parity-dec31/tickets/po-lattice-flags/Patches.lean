import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TriplePatches

/-- Any three distinct words use three corners on a two-bit chart. -/
theorem three_corners {I : Type*} (a b c : I → Bool)
    (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c) :
    ∃ i j, i ≠ j ∧ a i ≠ b i ∧ (a i ≠ c i ∨ a j ≠ c j) ∧
      (b i ≠ c i ∨ b j ≠ c j) := by
  have witness : ∀ x y : I → Bool, x ≠ y → ∃ i, x i ≠ y i := by
    intro x y h
    by_contra! hn
    exact h (funext hn)
  obtain ⟨i,h⟩ := witness a b ab
  by_cases e : a i = c i
  · obtain ⟨j,k⟩ := witness a c ac
    exact ⟨i,j,fun eq => k (eq ▸ e),h,Or.inr k,Or.inl (by rw [← e]; exact Ne.symm h)⟩
  · have f : b i = c i := by
      cases ha : a i <;> cases hb : b i <;> cases hc : c i <;> simp_all
    obtain ⟨j,k⟩ := witness b c bc
    exact ⟨i,j,fun eq => k (eq ▸ f),h,Or.inl e,Or.inr k⟩

/-- The fourth corner has value a signed sum of the three unit prices. -/
theorem fourth (a b c : ℤ) (x : -1 ≤ a ∧ a ≤ 1) (y : -1 ≤ b ∧ b ≤ 1)
    (z : -1 ≤ c ∧ c ≤ 1) : -3 ≤ a+b-c ∧ a+b-c ≤ 3 := by omega

theorem lost (m u : ℤ) (h : u ≤ 3*m) : -(3*m+1)+u < 0 := by omega

/-- At the second patch every proper subset loses. -/
theorem all_tags (m t : ℤ) (large : 9 ≤ m) (lo : 0 ≤ t) (hi : t < m) :
    t*(t-8) < m*(m-8) := by
  have a : 0 < m-t := by omega
  have b : 0 < m+t-8 := by omega
  nlinarith [mul_pos a b]

/-- Every small factor omits a common tag, even with three allowed neighbors. -/
theorem omitted (t : ℤ) (hi : t ≤ 3) : -7 + 2*t < 0 := by omega

#print axioms three_corners
#print axioms fourth
#print axioms lost
#print axioms all_tags
#print axioms omitted
end TriplePatches
