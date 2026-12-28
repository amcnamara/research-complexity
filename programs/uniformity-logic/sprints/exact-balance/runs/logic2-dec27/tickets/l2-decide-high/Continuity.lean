import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NearHigh
open Finset

-- On one fixed label, uses c w lists the words needed by one
-- positive certificate in cell c on seed w. Empty lists are allowed.
theorem lightWord (A C Ω : Finset ℕ) (uses : ℕ → ℕ → Finset ℕ)
    (b n : ℕ) (nonempty : 0 < Ω.card)
    (width : ∀ c ∈ C, ∀ w ∈ Ω, (uses c w).card ≤ b)
    (room : 6*n*C.card*b < A.card) :
    ∃ x ∈ A, ∀ c ∈ C, 6*n*(Ω.filter fun w => x ∈ uses c w).card < Ω.card := by
  let d (x c : ℕ) := (Ω.filter fun w => x ∈ uses c w).card
  have total (c : ℕ) (hc : c ∈ C) : ∑ x ∈ A, d x c ≤ Ω.card*b := by
    calc
      _ = ∑ x ∈ A, ∑ w ∈ Ω, if x ∈ uses c w then 1 else 0 := by
        simp [d, ← sum_filter]
      _ = ∑ w ∈ Ω, (A.filter fun x => x ∈ uses c w).card := by
        rw [sum_comm]
        apply sum_congr rfl
        intro w _
        rw [← sum_filter]
        simp
      _ ≤ ∑ _w ∈ Ω, b := by
        apply sum_le_sum
        intro w hw
        exact (card_le_card (show (A.filter fun x => x ∈ uses c w) ⊆ uses c w from
          fun x hx => (mem_filter.mp hx).2)).trans (width c hc w hw)
      _ = _ := by simp
  have cost : 6*n*(∑ x ∈ A, ∑ c ∈ C, d x c) < A.card*Ω.card := by
    rw [sum_comm]
    calc
      _ ≤ 6*n*(∑ _c ∈ C, Ω.card*b) := Nat.mul_le_mul_left _ (sum_le_sum total)
      _ = 6*n*C.card*b*Ω.card := by simp; ring
      _ < _ := Nat.mul_lt_mul_of_pos_right room nonempty
  by_contra! bad
  have pay : A.card*Ω.card ≤ 6*n*(∑ x ∈ A, ∑ c ∈ C, d x c) := by
    rw [mul_sum]
    calc
      _ = ∑ _x ∈ A, Ω.card := by simp
      _ ≤ _ := by
        apply sum_le_sum
        intro x hx
        obtain ⟨c,hc,h⟩ := bad x hx
        exact h.trans (Nat.mul_le_mul_left _ (single_le_sum (f := d x)
          (fun _ _ => Nat.zero_le _) hc))
  exact (not_lt_of_ge pay) cost

-- The deleted words harm fewer than a sixth of the seeds, even when
-- the certificate can choose words as a function of the full mask.
theorem erased (S Ω : Finset ℕ) (harm : ℕ → Finset ℕ) (n : ℕ)
    (seeds : 0 < Ω.card) (num : S.card ≤ n)
    (light : ∀ i ∈ S, 6*n*(harm i).card < Ω.card) :
    6*(S.biUnion harm).card < Ω.card := by
  by_cases h : S.Nonempty
  · apply Nat.lt_of_mul_lt_mul_left (a := n)
    calc
      n * (6*(S.biUnion harm).card) = 6*n*(S.biUnion harm).card := by ring
      _ ≤ 6*n*(∑ i ∈ S, (harm i).card) := Nat.mul_le_mul_left _ card_biUnion_le
      _ = ∑ i ∈ S, 6*n*(harm i).card := mul_sum _ _ _
      _ < ∑ _i ∈ S, Ω.card := sum_lt_sum (fun i hi => (light i hi).le)
        (by obtain ⟨i,hi⟩ := h; exact ⟨i,hi,light i hi⟩)
      _ = S.card*Ω.card := by simp
      _ ≤ n*Ω.card := Nat.mul_le_mul_right _ num
  · simp [not_nonempty_iff_eq_empty.mp h,seeds]

-- Padding to the same finite seed space retains the strict margins.
theorem central (full live harm : Finset ℕ) (U : ℕ)
    (mono : live ⊆ full) (survive : full \ harm ⊆ live)
    (few : 6*harm.card < U) :
    (U ≤ 2*full.card → U < 3*live.card) ∧
    (2*full.card < U → 3*live.card < 2*U) := by
  have h := card_le_card mono
  have h' := (le_card_sdiff harm full).trans (card_le_card survive)
  omega

-- Direct sample calculation, given the exact size of each pullback.
theorem pulls (I : Finset ℕ) (hit : ℕ → Finset ℕ) (U q : ℕ)
    (each : ∀ i ∈ I, (hit i).card*q ≤ U) :
    (I.biUnion hit).card*q ≤ I.card*U := by
  calc
    _ ≤ (∑ i ∈ I, (hit i).card)*q := Nat.mul_le_mul_right _ card_biUnion_le
    _ = ∑ i ∈ I, (hit i).card*q := sum_mul _ _ _
    _ ≤ ∑ _i ∈ I, U := sum_le_sum each
    _ = _ := by simp

#print axioms lightWord
#print axioms erased
#print axioms central
#print axioms pulls
end NearHigh
