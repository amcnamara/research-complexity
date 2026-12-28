import Sizes
import Mathlib.Data.Real.Basic

/-! Real weights and an arbitrary relation of erroneous seed/input pairs.
The inputs need not have a probability distribution. -/
namespace Minimum
open Finset
open scoped Classical

variable {I X : Type} {S : Finset I} {w : I → ℝ} {ε : ℝ} {M : ℕ}

lemma mass_le (small : ∀ i ∈ S, w i ≤ ε) {T : Finset I} (sub : T ⊆ S) :
    ∑ i ∈ T, w i ≤ T.card * ε := by
  rw [← nsmul_eq_mul]
  exact sum_le_card_nsmul _ _ _ fun i hi => small i (sub hi)

theorem heavy (total : ∑ i ∈ S, w i = 1) (pos : 0 ≤ ε)
    (gap : ((M-1 : ℕ) : ℝ)*ε < 1) (few : S.card < M) :
    ∃ i ∈ S, ε < w i := by
  by_contra! small
  have amt := mass_le small (Subset.refl S)
  have le : (S.card : ℝ) ≤ ((M-1 : ℕ) : ℝ) := Nat.cast_le.mpr (by omega)
  exact (lt_irrefl (1 : ℝ)) (total.symm.trans_le (amt.trans
    (mul_le_mul_of_nonneg_right le pos)) |>.trans_lt gap)

lemma twice (total : ∑ i ∈ S, w i = 1) (pos : 0 ≤ ε)
    (gap : ((M-1 : ℕ) : ℝ)*ε < 1) (cap : S.card ≤ M)
    (small : ∀ i ∈ S, w i ≤ ε) {i j : I} (hi : i ∈ S) (hj : j ∈ S) (ne : i ≠ j) :
    ε < w i + w j := by
  have sub : ({i,j} : Finset I) ⊆ S := insert_subset_iff.mpr ⟨hi,singleton_subset_iff.mpr hj⟩
  have two := card_le_card sub
  rw [card_pair ne] at two
  have bound := mass_le small (sdiff_subset (s := S) (t := {i,j}))
  have left : (S \ {i,j}).card + 1 ≤ M-1 := by
    rw [card_sdiff sub,card_pair ne]
    omega
  have cost := (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr left) pos).trans_lt gap
  rw [Nat.cast_add,Nat.cast_one,add_mul,one_mul] at cost
  have eq := sum_sdiff (f := w) sub
  rw [sum_pair ne,total] at eq
  linarith only [eq,bound,cost]

/-- If each seed fails somewhere, the pointwise bound is equivalent to
full support at the cap, small atoms and disjoint errors. -/
theorem criterion (bad : X → Finset I) (sub : ∀ x, bad x ⊆ S)
    (inexact : ∀ i ∈ S, ∃ x, i ∈ bad x)
    (nonneg : ∀ i ∈ S, 0 ≤ w i) (total : ∑ i ∈ S, w i = 1)
    (pos : 0 ≤ ε) (gap : ((M-1 : ℕ) : ℝ)*ε < 1) (cap : S.card ≤ M) :
    (∀ x, ∑ i ∈ bad x, w i ≤ ε) ↔
    S.card = M ∧ (∀ i ∈ S, w i ≤ ε) ∧ (∀ x, (bad x).card ≤ 1) := by
  constructor
  · intro valid
    have small (i) (hi : i ∈ S) : w i ≤ ε := by
      obtain ⟨x,err⟩ := inexact i hi
      exact (single_le_sum (fun j h => nonneg j (sub x h)) err).trans (valid x)
    have full : S.card = M := by
      by_contra ne
      obtain ⟨i,hi,gt⟩ := heavy total pos gap (by omega : S.card < M)
      exact not_lt_of_ge (small i hi) gt
    refine ⟨full,small,fun x => card_le_one.mpr ?_⟩
    intro i hi j hj
    apply Classical.byContradiction
    intro hne
    have both : ({i,j} : Finset I) ⊆ bad x :=
      insert_subset_iff.mpr ⟨hi,singleton_subset_iff.mpr hj⟩
    have pair := sum_le_sum_of_subset_of_nonneg (f := w) both
      (fun k hk _ => nonneg k (sub x hk))
    rw [sum_pair hne] at pair
    exact not_le_of_gt (twice total pos gap cap small (sub x hi) (sub x hj) hne)
      (pair.trans (valid x))
  rintro ⟨_,small,unique⟩ x
  have one : ((bad x).card : ℝ) ≤ 1 := by exact_mod_cast unique x
  exact (mass_le small (sub x)).trans (mul_le_of_le_one_left pos one)

theorem gap_of_ceiling {n t : ℕ} (lo : (M-1)*t^2 < n^2) :
    ((M-1 : ℕ) : ℝ)*((t : ℝ)^2 / (n : ℝ)^2) < 1 := by
  have hn : 0 < n := by
    by_contra! h
    have e : n = 0 := by omega
    simp [e] at lo
  rw [← mul_div_assoc,div_lt_iff₀ (by positivity : (0:ℝ) < (n:ℝ)^2),one_mul]
  exact_mod_cast lo

#print axioms heavy
#print axioms twice
#print axioms criterion
#print axioms gap_of_ceiling
end Minimum
