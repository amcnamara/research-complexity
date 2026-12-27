import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Tactic.Linarith

/-!
Finite steps in charge.md. The tail is for a product of label distributions
given the raw words. The last theorem removes unretained labels *after*
dropping the injection condition. Neither step assumes conditional fairness
of unread bits under the original global density cutoff.
-/
namespace DenseCharge
open Finset

/-- With density cap A = 2^T and point price Q = 2^m this gives 2^(m+B-T).
A dummy label with peak one is allowed. No normalization is required beyond
the individual bounds, so the lemma also works for subprobabilities. -/
theorem label_tail {J : Type*} [Fintype J] [DecidableEq J] {L : J → Type*}
    [∀ j, Fintype (L j)] (p peak : (j : J) → L j → ℝ)
    (price : ((j : J) → L j) → ℝ) (A Q : ℝ)
    (hp : ∀ j y, 0 ≤ p j y) (hk : ∀ j y, 0 ≤ peak j y)
    (hbound : ∀ j y, p j y * peak j y ≤ 1)
    (hprice : ∀ y, 0 ≤ price y ∧ price y ≤ Q) (hQ : 0 ≤ Q) :
    A * (∑ y : (j : J) → L j,
      if A < ∏ j, peak j (y j) then (∏ j, p j (y j)) * price y else 0)
    ≤ (∏ j, (Fintype.card (L j) : ℝ)) * Q := by
  rw [Finset.mul_sum]
  calc
    _ ≤ ∑ _y : (j : J) → L j, Q := by
      apply Finset.sum_le_sum
      intro y _
      split
      · rename_i ha
        have h : (∏ j, p j (y j)) * (∏ j, peak j (y j)) ≤ 1 := by
          rw [← Finset.prod_mul_distrib]
          exact Finset.prod_le_one (fun j _ => mul_nonneg (hp j _) (hk j _))
            (fun j _ => hbound j _)
        have h' : A * (∏ j, p j (y j)) ≤ 1 := by
          rw [mul_comm]
          exact (mul_le_mul_of_nonneg_left ha.le
            (Finset.prod_nonneg fun j _ => hp j (y j))).trans h
        rw [← mul_assoc]
        exact (mul_le_of_le_one_left (hprice y).1 h').trans (hprice y).2
      · simpa using hQ
    _ = _ := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ, Fintype.card_pi, Nat.cast_prod]

/-- The exponential moment bound for *fixed* raw words and fine labels.
W chooses the retained factors. part w can replace D in the indicator because
the maxima have nonnegative logarithms. -/
theorem retain_indicator {Ω : Type*} (W : Finset Ω) (μ part kept : Ω → ℝ)
    (D T full slope rate : ℝ)
    (hμ : ∀ w ∈ W, 0 ≤ μ w) (hone : ∑ w ∈ W, μ w = 1)
    (hle : ∀ w ∈ W, part w ≤ D) (hs : 0 ≤ slope)
    (hkeep : rate * full ≤ ∑ w ∈ W, μ w * kept w) :
    (if D ≤ T then Real.exp (slope * rate * full) else 0) ≤
      ∑ w ∈ W, μ w * (if part w ≤ T then Real.exp (slope * kept w) else 0) := by
  split
  · rename_i h
    have hj := convexOn_exp.map_sum_le (p := fun w => slope * kept w) hμ hone
      (fun _ _ => Set.mem_univ _)
    simp only [smul_eq_mul] at hj
    refine le_trans ?_ (le_trans hj ?_)
    · apply Real.exp_le_exp.mpr
      rw [mul_assoc]
      apply le_trans (mul_le_mul_of_nonneg_left hkeep hs)
      rw [Finset.mul_sum]
      exact le_of_eq (Finset.sum_congr rfl fun w _ => mul_left_comm slope (μ w) (kept w))
    · apply Finset.sum_le_sum
      intro w hw
      rw [if_pos ((hle w hw).trans h)]
  · apply Finset.sum_nonneg
    intro w hw
    apply mul_nonneg (hμ w hw)
    split
    · exact (Real.exp_pos _).le
    · exact le_rfl

/-- Given the retained raw bits, x denotes the unread bits, y the retained
labels, z the discarded labels. The latter law may depend on both x and y.
The retained cost includes the relaxed indicator and can depend on x. -/
theorem forget_labels {X Y Z : Type*} [Fintype X] [Fintype Y] [Fintype Z]
    (p : X → ℝ) (q : Y → ℝ) (r : X → Y → Z → ℝ) (cost : X → Y → ℝ)
    (hr : ∀ x y, ∑ z, r x y z = 1) :
    (∑ x, p x * ∑ y, q y * ∑ z, r x y z * cost x y) =
      ∑ y, q y * ∑ x, p x * cost x y := by
  have h (x : X) (y : Y) : ∑ z, r x y z * cost x y = cost x y := by
    rw [← Finset.sum_mul, hr, one_mul]
  simp only [h, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun y _ =>
    Finset.sum_congr rfl fun x _ => mul_left_comm (p x) (q y) (cost x y)

#print axioms label_tail
#print axioms retain_indicator
#print axioms forget_labels

end DenseCharge
