import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Sum the common-law charges, and record two finite packing implications. -/
namespace AdaptiveAggregate
open Finset
noncomputable section

/-- W and Z stand for the count window and its complement.
hit is the first cell sum at the new height. light is the second.
ninth is the first sum at one ninth. main is the signed contribution
of one count to (24). A negative tail costs at most loss. -/
theorem commonPrice {X : Type*} (W Z : Finset X)
    (hit light ninth main : X → ℝ)
    (second third secondNinth budget loss L J : ℝ)
    (window : ∀ k ∈ W, hit k + light k ≤ main k + 4 * ninth k + 2)
    (tail : ∀ k ∈ Z, hit k + light k ≤ 4 * ninth k)
    (mainPrice : ∑ k ∈ W, main k + ∑ k ∈ Z, main k ≤ budget)
    (tailBound : -loss ≤ ∑ k ∈ Z, main k)
    (pairA : ∑ k ∈ W, ninth k + ∑ k ∈ Z, ninth k + secondNinth ≤ L)
    (pairB : ∑ k ∈ W, ninth k + ∑ k ∈ Z, ninth k + third ≤ J)
    (three : second ≤ 3 * secondNinth) :
    (∑ k ∈ W, (hit k + light k)) + (∑ k ∈ Z, (hit k + light k)) +
      second + third ≤ budget + 2 * W.card + 3*L + J + loss := by
  have w := sum_le_sum window
  have z := sum_le_sum tail
  rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul] at w
  rw [sum_add_distrib, ← mul_sum] at z
  rw [sum_add_distrib, sum_add_distrib]
  linarith

/-- Weighted charges on positive words, the dual cost in (13).
The wordwise premise is obtained by averaging subadditivity over (11). -/
theorem partitionPrice {X J : Type*} (I : Finset X) (K : Finset J)
    (target : X → ℝ) (component : J → X → ℝ)
    (mult leak : J → ℝ) (R : ℝ)
    (nonneg : ∀ j ∈ K, 0 ≤ mult j)
    (split : ∀ x ∈ I, target x ≤ ∑ j ∈ K, mult j * component j x)
    (unitPrice : ∀ j ∈ K, ∑ x ∈ I, component j x ≤ 1 + R * leak j) :
    ∑ x ∈ I, target x ≤ ∑ j ∈ K, mult j + R * ∑ j ∈ K, mult j * leak j := by
  refine (sum_le_sum split).trans ?_
  rw [sum_comm, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro j hj
  rw [← mul_sum]
  linarith only [mul_le_mul_of_nonneg_left (unitPrice j hj) (nonneg j hj)]

/-- Sum the nonnegative savings of the lower clipping threshold,
as used to obtain (17). -/
theorem littleMass {X : Type*} (I : Finset X) (u : X → ℝ) (h d : ℝ)
    (hh : 0 ≤ h) (d0 : 0 ≤ d) (d1 : d ≤ 1) :
    (1-d)*(∑ i ∈ I, min (u i) h) +
      d*(∑ i ∈ I, if u i ≤ (1-d)*h then u i else 0) ≤
      ∑ i ∈ I, min (u i) ((1-d)*h) := by
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  by_cases c : u i ≤ (1-d)*h
  · have low : u i ≤ h := by nlinarith
    rw [if_pos c, min_eq_left low, min_eq_left c]
    exact le_of_eq (by ring)
  · rw [if_neg c, mul_zero, add_zero, min_eq_right (le_of_not_ge c)]
    exact mul_le_mul_of_nonneg_left (min_le_right _ _) (by linarith)

/-- The overlap comparison in (33) on the retained indices, given the
pair bounds. E is the bounded-load event and D a subset of the holes in E.
Weights are word probabilities. The common kernel cancels, and the cross
moment needs a lower estimate because the error is a squared difference. -/
theorem overlap {X : Type*} (D E : Finset X)
    (w h q : X → ℝ) (c J K eps : ℝ)
    (sub : D ⊆ E) (prob : ∀ x ∈ E, 0 ≤ w x)
    (c0 : 0 ≤ c)
    (deficit : ∀ x ∈ D, h x ≤ c/2)
    (positive : ∀ x ∈ D, c ≤ q x)
    (pair : ∑ x ∈ E, w x * h x ^ 2 ≤ J + K + eps)
    (mixed : K - eps ≤ ∑ x ∈ E, w x * (h x * q x))
    (smooth : ∑ x ∈ E, w x * q x ^ 2 ≤ K + eps) :
    (∑ x ∈ D, w x) * (c/2)^2 ≤ J + 4 * eps := by
  have lower : (∑ x ∈ D, w x) * (c/2)^2 ≤
      ∑ x ∈ E, w x * (h x - q x)^2 := by
    rw [sum_mul]
    refine le_trans (sum_le_sum (s := D) (g := fun x => w x * (h x - q x)^2) ?_) ?_
    · intro x hx
      apply mul_le_mul_of_nonneg_left _ (prob x (sub hx))
      have hx' : c/2 ≤ q x - h x := by linarith [deficit x hx, positive x hx]
      rw [sub_sq_comm]
      exact pow_le_pow_left₀ (by linarith : 0 ≤ c/2) hx' 2
    · exact sum_le_sum_of_subset_of_nonneg sub (fun x hx _ =>
        mul_nonneg (prob x hx) (sq_nonneg _))
  have expand (x : X) : w x * (h x - q x)^2 =
      w x * h x^2 - 2 * (w x * (h x * q x)) + w x * q x^2 := by ring
  simp only [expand, sum_add_distrib, sum_sub_distrib, ← mul_sum] at lower
  linarith only [lower, pair, mixed, smooth]

end
end AdaptiveAggregate

#print axioms AdaptiveAggregate.commonPrice
#print axioms AdaptiveAggregate.partitionPrice
#print axioms AdaptiveAggregate.littleMass
#print axioms AdaptiveAggregate.overlap
