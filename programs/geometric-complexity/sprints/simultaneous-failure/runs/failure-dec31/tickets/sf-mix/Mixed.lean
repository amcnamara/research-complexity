import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
Two steps of the section and recourse proofs. The first is the row-norm
calculation after deleting the endpoints of a pair. The second takes scaled
dual multipliers and an arbitrary translation-indexed residual factorization
and supplies nonnegative factors with the extra empty row.
-/

namespace FailureMix
open Finset
noncomputable section

/-- Deleting the two matched endpoints in the same block preserves zero
sum and loses exactly the two entries used in the estimate (4). -/
theorem deletePair {I : Type} [Fintype I] [DecidableEq I]
    (H : I → I → ℝ) (hs : ∀ a b, H a b = H b a)
    (hd : ∀ a, H a a = 0) (hz : ∀ a, ∑ b, H a b = 0)
    (i j : I) (hne : i ≠ j) :
    (∑ a ∈ (univ.erase i).erase j, (H a i - H a j)) = 0 ∧
    (∑ a ∈ (univ.erase i).erase j, (H a i - H a j)^2) =
      (∑ a, (H a i - H a j)^2) - 2 * H i j ^ 2 := by
  have hj : j ∈ (univ.erase i : Finset I) := by simp [Ne.symm hne]
  have hcol (t : I) : ∑ a, H a t = 0 := by
    rw [sum_congr rfl (fun a _ => hs a t), hz]
  constructor
  · rw [sum_erase_eq_sub hj, sum_erase_eq_sub (mem_univ i), sum_sub_distrib,
        hcol, hcol, hd, hd, hs j i]
    ring
  · rw [sum_erase_eq_sub hj, sum_erase_eq_sub (mem_univ i), hd, hd, hs j i]
    ring

/-- (8) after division by the common scale. R is the nonempty-row type,
B is the column type, I indexes physical inequalities, J translations
and T arbitrary nonnegative factors of the remaining matrix. -/
theorem translate {R B I J T : Type} [Fintype I] [Fintype T]
    (pick : R → J) (f : R → I → ℝ) (m : I → B → ℝ)
    (e : I → J → ℝ) (g : I → J → T → ℝ) (h : T → B → ℝ)
    (hf : ∀ r i, 0 ≤ f r i) (hm : ∀ i b, 0 ≤ m i b)
    (he : ∀ i j, 0 ≤ e i j) (hg : ∀ i j t, 0 ≤ g i j t) (hh : ∀ t b, 0 ≤ h t b)
    (δ : R → ℝ) (hd : ∀ r, δ r ≤ 1) (score : R → B → ℝ)
    (hv : ∀ r b, (∑ i, f r i *
       (m i b + e i (pick r) + ∑ t, g i (pick r) t * h t b)) = score r b + δ r) :
    ∃ (U : Option R → Option (I ⊕ T) → ℝ) (V : Option (I ⊕ T) → B → ℝ),
      (∀ r t, 0 ≤ U r t) ∧ (∀ t b, 0 ≤ V t b) ∧
      (∀ b, (∑ t, U none t * V t b) = 2) ∧
      (∀ r b, (∑ t, U (some r) t * V t b) = score r b + 1) ∧
      Fintype.card (Option (I ⊕ T)) = Fintype.card I + Fintype.card T + 1 := by
  let U : Option R → Option (I ⊕ T) → ℝ
    | none, none => 2
    | none, some _ => 0
    | some r, none => 1 - δ r + ∑ i, f r i * e i (pick r)
    | some r, some (.inl i) => f r i
    | some r, some (.inr t) => ∑ i, f r i * g i (pick r) t
  let V : Option (I ⊕ T) → B → ℝ
    | none, _ => 1
    | some (.inl i), b => m i b
    | some (.inr t), b => h t b
  refine ⟨U, V, ?_, ?_, ?_, ?_, by simp⟩
  · rintro (_ | r) (_ | (i | t))
    · exact zero_le_two
    · exact le_rfl
    · exact le_rfl
    · exact add_nonneg (sub_nonneg.mpr (hd r))
        (sum_nonneg fun i _ => mul_nonneg (hf r i) (he i _))
    · exact hf r i
    · exact sum_nonneg fun i _ => mul_nonneg (hf r i) (hg i _ t)
  · rintro (_ | (i | t)) b
    · exact zero_le_one
    · exact hm i b
    · exact hh t b
  · intro b
    simp [Fintype.sum_option, U, V]
  · intro r b
    rw [Fintype.sum_option, Fintype.sum_sum_type]
    have mix : (∑ t, (∑ i, f r i * g i (pick r) t) * h t b) =
        ∑ i, f r i * ∑ t, g i (pick r) t * h t b := by
      simp only [sum_mul, mul_sum, mul_assoc]
      rw [sum_comm]
    simp only [U, V, mul_one, mix]
    have hx := hv r b
    simp only [mul_add, sum_add_distrib] at hx
    linarith

#print axioms deletePair
#print axioms translate
end
end FailureMix
