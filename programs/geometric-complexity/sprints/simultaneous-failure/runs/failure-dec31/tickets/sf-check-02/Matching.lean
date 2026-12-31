import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Within-block energy of off-diagonal matching contrasts.
All ordered endpoints are counted. Diagonal coincidences within a pair
can be included because the corresponding contrasts vanish. -/

namespace SectionCheck
open Finset

variable {α : Type*}

private theorem differences (s : Finset α) (v : α → ℝ) (hv : ∑ i ∈ s, v i = 0) :
    (∑ i ∈ s, ∑ j ∈ s, (v i - v j)^2) = 2 * (s.card : ℝ) * ∑ i ∈ s, (v i)^2 := by
  have row (i : α) : (∑ j ∈ s, (v i - v j)^2) =
      (s.card : ℝ) * (v i)^2 + ∑ j ∈ s, (v j)^2 := by
    simp_rw [sub_sq, sum_add_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul, ← mul_sum, hv]
    ring
  simp_rw [row, sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum]
  ring

variable [Fintype α] [DecidableEq α]

/-- The row pair i,j removes two entries. For i=j both sides vanish. -/
private theorem contrast (H : α → α → ℝ) (symm : ∀ i j, H i j = H j i)
    (diag : ∀ i, H i i = 0) (zero : ∀ i, ∑ k, H i k = 0) (i j : α) :
    (∑ k ∈ (univ.erase i).erase j, ∑ l ∈ (univ.erase i).erase j,
       ((H i k - H j k) - (H i l - H j l))^2) =
      2 * ((Fintype.card α : ℝ) - 2) * ((∑ k, (H i k - H j k)^2) - 2 * H i j ^ 2) := by
  by_cases hij : i = j
  · subst j
    simp [diag]
  have hj : j ∈ (univ.erase i : Finset α) := by simp [Ne.symm hij]
  have hi : i ∈ (univ : Finset α) := mem_univ i
  have z : ∑ k ∈ (univ.erase i).erase j, (H i k - H j k) = 0 := by
    rw [sum_erase_eq_sub hj, sum_erase_eq_sub hi, sum_sub_distrib, zero, zero,
        diag, diag, symm j i]
    ring
  rw [differences _ (fun k => H i k - H j k) z,
      sum_erase_eq_sub hj, sum_erase_eq_sub hi, diag, diag, symm j i]
  have card : (((univ.erase i).erase j).card : ℝ) = (Fintype.card α : ℝ) - 2 := by
    rw [card_erase_of_mem hj, Nat.cast_sub (card_pos.mpr ⟨j, hj⟩),
        card_erase_of_mem hi, Nat.cast_sub (card_pos.mpr ⟨i, hi⟩), card_univ]
    push_cast
    ring
  rw [card]
  ring

/-- Divide by 4(r-1)(r-3) for an ordered pair of distinct matched edges.
The resulting factor (r-2)/(r-3) is at least one for r ≥ 4. -/
theorem matchingEnergy (H : α → α → ℝ) (symm : ∀ i j, H i j = H j i)
    (diag : ∀ i, H i i = 0) (zero : ∀ i, ∑ k, H i k = 0) :
    (∑ i, ∑ j, ∑ k ∈ (univ.erase i).erase j, ∑ l ∈ (univ.erase i).erase j,
        ((H i k - H j k) - (H i l - H j l))^2) =
      4 * ((Fintype.card α : ℝ) - 1) * ((Fintype.card α : ℝ) - 2) *
        ∑ i, ∑ k, (H i k)^2 := by
  have col (k : α) : ∑ i, H i k = 0 := by
    rw [sum_congr rfl (fun i _ => symm i k), zero]
  have allPairs : (∑ i, ∑ j, ∑ k, (H i k - H j k)^2) =
      2 * (Fintype.card α : ℝ) * ∑ i, ∑ k, (H i k)^2 := by
    calc
      _ = ∑ i, ∑ k, ∑ j, (H i k - H j k)^2 :=
        sum_congr rfl fun i _ => sum_comm
      _ = ∑ k, ∑ i, ∑ j, (H i k - H j k)^2 := sum_comm
      _ = ∑ k, 2 * (Fintype.card α : ℝ) * ∑ i, (H i k)^2 := by
        apply sum_congr rfl
        intro k _
        simpa only [card_univ] using differences univ (fun i => H i k) (col k)
      _ = _ := by rw [← mul_sum, sum_comm]
  simp_rw [contrast H symm diag zero, ← mul_sum, sum_sub_distrib]
  simp_rw [← mul_sum, allPairs]
  ring

#print axioms SectionCheck.matchingEnergy
end SectionCheck
