import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

/- In a basis extending one chosen from the low-rank vectors, the
   bilinear image is the sum of the images of the basis stars.
   Bound its dimension from the ranks on the two parts of the basis. -/
namespace StarRank
open Module
variable {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
variable {I : Type*}

theorem joinRank (U : I → Submodule ℝ V) (s : Finset I) (r : ℕ)
    (h : ∀ i ∈ s, finrank ℝ (U i) ≤ r) :
    finrank ℝ (s.sup U : Submodule ℝ V) ≤ s.card * r := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.card_insert_of_not_mem hi, Nat.succ_mul, Nat.add_comm, Finset.sup_insert]
    exact (Submodule.finrank_add_le_finrank_add_finrank _ _).trans
      (Nat.add_le_add (h i (Finset.mem_insert_self _ _))
        (ih (fun j hj => h j (Finset.mem_insert_of_mem hj))))

theorem spanBudget (U : I → Submodule ℝ V) (low rest : Finset I) (r q : ℕ)
    (hl : ∀ i ∈ low, finrank ℝ (U i) ≤ r)
    (hr : ∀ i ∈ rest, finrank ℝ (U i) ≤ q)
    (hc : low.card ≤ q) :
    finrank ℝ ((low.sup U) ⊔ (rest.sup U) : Submodule ℝ V) ≤
      q * r + rest.card * q := by
  exact (Submodule.finrank_add_le_finrank_add_finrank _ _).trans
    (Nat.add_le_add ((joinRank U low r hl).trans (Nat.mul_le_mul_right _ hc))
      (joinRank U rest q hr))

#print axioms spanBudget
end StarRank
