import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace MixtureLocal

open Finset

/-- Equal integer sums force signs on both sides of each different center. -/
theorem split (a b c i j k : ℤ) (h : a + b + c = i + j + k)
    (ne : ¬ (a = i ∧ b = j ∧ c = k)) :
    (a < i ∨ b < j ∨ c < k) ∧ (i < a ∨ j < b ∨ k < c) := by
  omega

variable {ι : Type*}

theorem subset_mass (s : Finset ι) (t : ℕ) :
    ∑ u ∈ s.powerset, t^u.card = (1+t)^s.card := by
  simpa only [prod_const] using (prod_one_add (f := fun _ : ι => t) s).symm

/-- Active sets of all attained faces are distinct. Each lies below
    some minimal attained face in the order on active sets. -/
theorem family_bound [DecidableEq ι] (allFaces terminals : Finset (Finset ι)) (t : ℕ)
    (h : ∀ x ∈ allFaces, ∃ y ∈ terminals, x ⊆ y) :
    ∑ x ∈ allFaces, t^x.card ≤ ∑ y ∈ terminals, (1+t)^y.card := by
  calc
    _ ≤ ∑ x ∈ allFaces, ∑ y ∈ terminals, if x ⊆ y then t^x.card else 0 := by
      apply sum_le_sum
      intro x hx
      obtain ⟨y, hy, hxy⟩ := h x hx
      have hh := single_le_sum (f := fun z : Finset ι => if x ⊆ z then t^x.card else 0)
        (fun _ _ => Nat.zero_le _) hy
      simpa [hxy] using hh
    _ = ∑ y ∈ terminals, ∑ x ∈ allFaces, if x ⊆ y then t^x.card else 0 := sum_comm
    _ ≤ _ := by
      apply sum_le_sum
      intro y _
      rw [← sum_filter, ← subset_mass]
      apply sum_le_sum_of_subset_of_nonneg
      · intro x hx
        exact mem_powerset.mpr (mem_filter.mp hx).2
      · intro _ _ _
        exact Nat.zero_le _

/-- Each layer has a lower ratio for all possible children. -/
theorem layer {J : Type*} (s : Finset J) (cost Z : J → ℕ)
    (t z lower : ℕ) (bound : ∑ j ∈ s, (1+t)^(cost j) * Z j ≤ z)
    (h : ∀ j ∈ s, lower ≤ Z j) :
    (∑ j ∈ s, (1+t)^(cost j)) * lower ≤ z := by
  rw [sum_mul]
  exact (sum_le_sum fun j hj => Nat.mul_le_mul_left _ (h j hj)).trans bound

#print axioms split
#print axioms subset_mass
#print axioms family_bound
#print axioms layer

end MixtureLocal
