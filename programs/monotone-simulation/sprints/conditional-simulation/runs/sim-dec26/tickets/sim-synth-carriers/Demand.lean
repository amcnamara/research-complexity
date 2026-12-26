import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Carriers
open Finset
variable {J E : Type} [DecidableEq E]

/-- A guard requesting U increases the total number of requests, counted
    separately on each specified set, by at most |U| times the maximum load. -/
theorem surcharge (s : Finset J) (price proof : J → Finset E) (U : Finset E)
    (D : ℕ) (load : ∀ e ∈ U, (s.filter (fun j => e ∈ price j)).card ≤ D) :
    ∑ j ∈ s, ((proof j ∪ U) ∩ price j).card ≤
        (∑ j ∈ s, (proof j ∩ price j).card) + U.card * D := by
  have mass : (∑ j ∈ s, (U ∩ price j).card) ≤ U.card * D := by
    have key : ∀ j, (U ∩ price j).card = ∑ e ∈ U, if e ∈ price j then 1 else 0 := by
      intro j
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
      congr 1
    simp_rw [key]
    rw [sum_comm]
    calc
      _ ≤ ∑ _e ∈ U, D := by
        apply sum_le_sum
        intro e he
        rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
        exact load e he
      _ = _ := by simp
  calc
    _ ≤ ∑ j ∈ s, ((proof j ∩ price j).card + (U ∩ price j).card) := by
      apply sum_le_sum
      intro j _
      rw [union_inter_distrib_right]
      exact card_union_le _ _
    _ ≤ _ := by rw [sum_add_distrib]; exact Nat.add_le_add_left mass _

/-- At one input, every enabled proof of every surviving masked copy
    has to supply the decoded absent labels. The copy may depend on the input. -/
theorem inherited (price mask : J → Finset E) (U : Finset E)
    (H : J → Finset E → Prop)
    (guard : ∀ j T, H j T → U ⊆ T)
    (j : J) (T : Finset E) (ht : H j (T \ mask j)) :
    (price j ∩ U).card ≤ (T ∩ price j).card ∧ Disjoint U (mask j) := by
  have hs := guard j _ ht
  constructor
  · apply card_le_card
    intro e he
    obtain ⟨hp,hu⟩ := mem_inter.mp he
    exact mem_inter.mpr ⟨(mem_sdiff.mp (hs hu)).1,hp⟩
  · exact disjoint_left.mpr fun _ hu => (mem_sdiff.mp (hs hu)).2

/-- Demand every pool position outside the planted clique. -/
theorem pool (A K P : Finset E) (hs : P ⊆ A) :
    (P ∩ (A \ K)).card + (P ∩ K).card = P.card := by
  have h : P ∩ (A \ K) = P \ K := by
    ext x
    constructor
    · intro hx
      obtain ⟨hp,hy⟩ := mem_inter.mp hx
      exact mem_sdiff.mpr ⟨hp,(mem_sdiff.mp hy).2⟩
    · intro hx
      obtain ⟨hp,hk⟩ := mem_sdiff.mp hx
      exact mem_inter.mpr ⟨hp,mem_sdiff.mpr ⟨hs hp,hk⟩⟩
  rw [h, card_sdiff_add_card_inter]

#print axioms surcharge
#print axioms inherited
#print axioms pool
end Carriers
