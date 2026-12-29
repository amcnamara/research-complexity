import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace TightIncidence
open Finset
variable {V : Type} [DecidableEq V]

/-- T already contains only the prescribed centers. Remove B before counting
the possible centers contributed by one extension. -/
theorem one (B E : Finset V) (j : ℕ) (T : Finset (Finset V))
    (common : ∀ C ∈ T, B ⊆ C ∧ C.card = j) (sub : B ⊆ E) :
    (T.filter (fun C => C ⊆ E)).card ≤ (E.card-B.card).choose (j-B.card) := by
  rw [← card_sdiff sub, ← card_powersetCard]
  apply card_le_card_of_injOn (fun C => C \ B)
  · intro C h
    obtain ⟨hc, he⟩ := mem_filter.mp h
    obtain ⟨hb, hj⟩ := common C hc
    exact mem_powersetCard.mpr ⟨sdiff_subset_sdiff he (Subset.refl _),
      by rw [card_sdiff hb, hj]⟩
  · intro C hc D hd he
    have hC := (common C (mem_filter.mp hc).1).1
    have hD := (common D (mem_filter.mp hd).1).1
    change C \ B = D \ B at he
    rw [← sdiff_union_of_subset hC, he, sdiff_union_of_subset hD]

/-- Double count incidences inside the link of B. -/
theorem count (B : Finset V) (j r k : ℕ) (T F : Finset (Finset V))
    (common : ∀ C ∈ T, B ⊆ C ∧ C.card = j)
    (family : ∀ E ∈ F, B ⊆ E ∧ E.card = r)
    (tight : ∀ C ∈ T, (F.filter (fun E => C ⊆ E)).card = k^(r-j))
    (cap : F.card ≤ k^(r-B.card)) :
    T.card * k^(r-j) ≤ k^(r-B.card) * (r-B.card).choose (j-B.card) := by
  calc
    _ = ∑ C ∈ T, ∑ E ∈ F, if C ⊆ E then 1 else (0:ℕ) := by
      simp_rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
      rw [sum_congr rfl tight, sum_const, smul_eq_mul]
    _ ≤ ∑ _E ∈ F, (r-B.card).choose (j-B.card) := by
      rw [sum_comm]
      apply sum_le_sum
      intro E he
      obtain ⟨hb, hr⟩ := family E he
      rw [← sum_filter, sum_const, smul_eq_mul, mul_one, ← hr]
      exact one B E j T common hb
    _ ≤ _ := by
      rw [sum_const, smul_eq_mul]
      exact Nat.mul_le_mul_right _ cap

end TightIncidence

#print axioms TightIncidence.one
#print axioms TightIncidence.count
