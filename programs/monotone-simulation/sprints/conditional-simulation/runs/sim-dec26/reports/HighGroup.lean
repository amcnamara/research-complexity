import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace HighGroup
open Finset

/-- Once the distinguished high bit passes its guard, the old graph at the
exact upper weight can only lose edges.  Soundness is needed at that total only. -/
theorem restore {I E : Type} [DecidableEq I]
    (f : Finset I → Prop) (mono : ∀ A B, A ⊆ B → f A → f B)
    (Y J : Finset I) (i : I) (marks : Finset E) (a g h : ℕ)
    (guard : i ∈ Y) (apart : i ∉ J)
    (lo : a ≤ Y.card + g) (hi : Y.card ≤ a + g)
    (cheap : J.card ≤ h) (room : 2*g+h ≤ marks.card)
    (accepted : Prop)
    (upper : ∀ R : Finset E, R ⊆ marks →
      (Y \ J).card + R.card = a + g → accepted → f (insert i (Y \ J))) :
    accepted → f Y := by
  have sub : Y \ J ⊆ Y := sdiff_subset
  have le := card_le_card sub
  have low := card_le_card_sdiff_add_card (s := Y) (t := J)
  have avail : a + g - (Y \ J).card ≤ marks.card := by omega
  obtain ⟨R, inside, eq⟩ := exists_subset_card_eq avail
  have hc : i ∈ Y \ J := mem_sdiff.mpr ⟨guard, apart⟩
  have claim := upper R inside (by omega)
  rw [insert_eq_of_mem hc] at claim
  exact fun ok => mono _ _ sub (claim ok)

/-- If a collection costs less than its size times a threshold then one
index has cost below threshold.  Costs may already include a scaling factor. -/
theorem light {I : Type} (U : Finset I) (z : I → ℕ) (t : ℕ)
    (bounds : ∑ i ∈ U, z i < U.card * t) :
    ∃ i ∈ U, z i < t := by
  by_contra no
  have all : ∀ i ∈ U, t ≤ z i := by
    intro i inside
    exact Nat.le_of_not_lt (fun low => no ⟨i, inside, low⟩)
  have count := sum_le_sum (s := U) all
  rw [sum_const, Nat.nsmul_eq_mul] at count
  exact (Nat.not_lt_of_le count) bounds

/-- All groups that must be guessed fit in the advertised allowance. -/
theorem heavy {I : Type} (U : Finset I) (z : I → ℕ) (d h : ℕ)
    (pos : 0 < d) (budget : ∑ i ∈ U, 2 * z i ≤ h * d) :
    (U.filter fun i => d < 2 * z i).card ≤ h := by
  let J := U.filter fun i => d < 2 * z i
  have count : J.card * d ≤ h * d := calc
    _ = ∑ _i ∈ J, d := by rw [sum_const, Nat.nsmul_eq_mul]
    _ ≤ ∑ i ∈ J, 2 * z i :=
      sum_le_sum fun _ hi => (mem_filter.mp hi).2.le
    _ ≤ ∑ i ∈ U, 2 * z i :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)
    _ ≤ _ := budget
  exact Nat.le_of_mul_le_mul_right count pos

#print axioms restore
#print axioms light
#print axioms heavy
end HighGroup
