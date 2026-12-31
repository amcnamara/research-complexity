import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ResidualCone
open Finset
noncomputable section
variable {I : Type*} [Fintype I]

def debt (d : I → ℝ) := ∑ i, max (-d i) 0
def keep (a E : ℝ) (d : I → ℝ) := min (2 * max (a-4*E) 0) (max (a-debt d) 0)
def takePart (b : ℝ) (d : I → ℝ) (i : I) := min b (max (d i - debt d) 0)

theorem debtNonneg (d : I → ℝ) : 0 ≤ debt d :=
  sum_nonneg (fun _ _ => le_max_right _ _)

theorem active {a E : ℝ} (d : I → ℝ)
    (h : 0 < a-4*E) (he : ∑ i, |d i| = E) :
    0 < keep a E d ∧ debt d ≤ a - keep a E d := by
  have hd : debt d ≤ E := by
    rw [← he]
    exact sum_le_sum fun i _ => max_le (neg_le_abs _) (abs_nonneg _)
  have hp : 0 < a - debt d := by linarith [debtNonneg d]
  rw [keep, max_eq_left hp.le, max_eq_left h.le]
  exact ⟨lt_min (by linarith) hp, by linarith [min_le_right (2*(a-4*E)) (a-debt d)]⟩

theorem posPart {b : ℝ} (d : I → ℝ) (i : I) (hb : 0 ≤ b) :
    0 ≤ takePart b d i ∧
    (0 < takePart b d i → debt d ≤ d i - takePart b d i) := by
  rw [takePart]
  refine ⟨le_min hb (le_max_right _ _),fun ht => ?_⟩
  have hx := lt_of_lt_of_le ht (min_le_right _ _)
  have hd := lt_of_lt_of_le hx (show max (d i - debt d) 0 ≤ d i - debt d by
    exact max_le le_rfl (by by_contra! hh; rw [max_eq_right hh.le] at hx; exact lt_irrefl _ hx))
  rw [max_eq_left hd.le]
  linarith [min_le_right b (d i - debt d)]

theorem offset {b : ℝ} (d : I → ℝ) (i : I) (hb : 0 ≤ b) :
    0 ≤ (d i - takePart b d i) + max (-d i) 0 := by
  obtain ⟨hn,ht⟩ := posPart d i hb
  rcases hn.eq_or_lt with h|h
  · linarith [le_max_left (-d i) 0]
  · linarith [debtNonneg d, ht h, le_max_right (-d i) 0]

/-- The same global debt bounds all coordinates of any chosen word. -/
theorem preserves {a b m : ℝ} (d : I → ℝ) (s : Finset I)
    (hb : 0 ≤ b) (budget : debt d ≤ a-b)
    (sep : m = 0 ∨ 1 ≤ m) (inside : 0 ≤ a*m + ∑ i ∈ s, d i) :
    0 ≤ (a-b)*m + ∑ i ∈ s, (d i - takePart b d i) := by
  have hneg : ∑ i ∈ s, max (-d i) 0 ≤ debt d :=
    sum_le_sum_of_subset_of_nonneg (subset_univ s) fun i _ _ => le_max_right _ _
  have hn := sum_nonneg (s := s) (fun i _ => offset d i hb)
  rw [sum_add_distrib] at hn
  rcases sep with hz|hm
  · rw [hz, mul_zero, zero_add] at inside ⊢
    by_cases h : ∃ i ∈ s, 0 < takePart b d i
    · obtain ⟨i,hi,hp⟩ := h
      have hh := single_le_sum (f := fun j => (d j - takePart b d j) + max (-d j) 0)
        (fun j _ => offset d j hb) hi
      rw [sum_add_distrib] at hh
      dsimp only at hh
      linarith [(posPart d i hb).2 hp, le_max_right (-d i) 0]
    · have eq : ∑ i ∈ s, takePart b d i = 0 := by
        refine sum_eq_zero fun i hi => ?_
        exact le_antisymm (le_of_not_gt fun hp => h ⟨i,hi,hp⟩) (posPart d i hb).1
      rwa [sum_sub_distrib, eq, sub_zero]
  · have hab : 0 ≤ a-b := (debtNonneg d).trans budget
    linarith [le_mul_of_one_le_right hab hm]

theorem identity (a b m : ℝ) (d : I → ℝ) (s : Finset I) :
    a*m + (∑ i ∈ s, d i) =
      ((a-b)*m + ∑ i ∈ s, (d i - takePart b d i)) + b*m + ∑ i ∈ s, takePart b d i := by
  rw [sum_sub_distrib]
  ring

/-- Vanishing as functions on an open set, including all residual coordinates. -/
theorem collapsed {a E : ℝ} (d : I → ℝ) (hp : ∀ i, 0 < d i)
    (he : ∑ i, |d i| = E) (ha : 8*E < a) :
    keep a E d = a ∧ ∀ i, takePart (keep a E d) d i = d i := by
  have hz : debt d = 0 := sum_eq_zero fun i _ => max_eq_right (neg_nonpos.mpr (hp i).le)
  have hn : 0 ≤ E := by linarith [show 0 ≤ ∑ i, |d i| from sum_nonneg fun i _ => abs_nonneg _]
  have hk : keep a E d = a := by
    rw [keep, hz, sub_zero, max_eq_left (by linarith : 0 ≤ a),
        max_eq_left (by linarith : 0 ≤ a-4*E), min_eq_right (by linarith)]
  refine ⟨hk,fun i => ?_⟩
  have hi : |d i| ≤ E := by
    rw [← he]
    exact single_le_sum (f := fun j => |d j|) (fun _ _ => abs_nonneg _) (mem_univ i)
  rw [takePart, hk, hz, sub_zero, max_eq_left (hp i).le, min_eq_right (by linarith [le_abs_self (d i)])]

#print axioms active
#print axioms posPart
#print axioms preserves
#print axioms identity
#print axioms collapsed
end
end ResidualCone
