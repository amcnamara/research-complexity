import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! A coordinate separated by an edge can be charged at the reciprocal
of the number of coordinates on which its endpoints differ. Contract a
heaviest witness and delete all differences before recursing. -/

namespace Slack
open Finset

theorem contract {I V : Type} (J : Finset I) (U : Finset V)
    (R : V → Finset I) (w : I → ℕ) (B : ℕ)
    (witness : ∀ i ∈ J, ∃ a ∈ U, ∃ b ∈ U, i ∉ R a ∧ i ∈ R b ∧
      ∃ D : Finset I, D.card * w i ≤ B ∧ ∀ j ∈ J, j ∉ D → (j ∈ R a ↔ j ∈ R b)) :
    ∑ i ∈ J, w i ≤ U.card * B := by
  classical
  induction U using Finset.strongInductionOn generalizing J with
  | _ U ih =>
    by_cases hJ : J.Nonempty
    · obtain ⟨i, hi, heavy⟩ := J.exists_max_image w hJ
      obtain ⟨a, ha, b, hb, ha0, hb1, D, price, agree⟩ := witness i hi
      have hne : b ≠ a := by rintro rfl; exact ha0 hb1
      have lift (v : V) (hv : v ∈ U) :
          ∃ u ∈ U.erase a, ∀ j ∈ J \ D, j ∈ R u ↔ j ∈ R v := by
        by_cases h : v = a
        · subst v
          exact ⟨b, mem_erase.mpr ⟨hne, hb⟩, fun j hj =>
            (agree j (mem_sdiff.mp hj).1 (mem_sdiff.mp hj).2).symm⟩
        exact ⟨v, mem_erase.mpr ⟨h, hv⟩, fun _ _ => Iff.rfl⟩
      have rest : ∑ j ∈ J \ D, w j ≤ (U.erase a).card * B := by
        apply ih _ (erase_ssubset ha)
        intro j hj
        obtain ⟨u, hu, v, hv, hu0, hv1, E, cost, same⟩ := witness j (mem_sdiff.mp hj).1
        obtain ⟨x, hx, sx⟩ := lift u hu
        obtain ⟨y, hy, sy⟩ := lift v hv
        exact ⟨x, hx, y, hy, (sx j hj).not.mpr hu0, (sy j hj).mpr hv1, E, cost,
          fun k hk hn => (sx k hk).trans
            ((same k (mem_sdiff.mp hk).1 hn).trans (sy k hk).symm)⟩
      have lost : ∑ j ∈ J ∩ D, w j ≤ B := by
        calc
          _ ≤ (J ∩ D).card • w i := sum_le_card_nsmul _ _ _ fun j hj =>
            heavy j (mem_inter.mp hj).1
          _ ≤ D.card * w i := Nat.mul_le_mul_right _ (card_le_card inter_subset_right)
          _ ≤ B := price
      rw [← sum_sdiff (show J ∩ D ⊆ J from inter_subset_left),
        show J \ (J ∩ D) = J \ D by ext j; simp,
        ← card_erase_add_one ha, Nat.add_mul, Nat.one_mul]
      exact Nat.add_le_add rest lost
    · simp [not_nonempty_iff_eq_empty.mp hJ]

#print axioms contract
end Slack
