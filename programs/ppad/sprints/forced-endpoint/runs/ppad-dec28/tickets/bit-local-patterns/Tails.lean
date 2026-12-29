import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PatternTails
open Finset

/-- The coefficient of a sign support is tested only where all its
required marks are present. w is the probability weight times that mask. -/
theorem supportTest {ι : Type} (I : Finset ι) (w x : ι → ℝ)
    {r : ℝ} (hw : ∀ i ∈ I, 0 ≤ w i) (hr : ∑ i ∈ I, w i ≤ r) :
    (∑ i ∈ I, w i*x i)^2 ≤ r * ∑ i ∈ I, w i*(x i)^2 := by
  have hp : ∀ i ∈ I, 0 ≤ w i*(x i)^2 :=
    fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  apply le_trans _ (mul_le_mul_of_nonneg_right hr (sum_nonneg hp))
  apply sum_sq_le_sum_mul_sum_of_sq_eq_mul I hw hp
  intro i _
  ring

/-- The norm cost of evaluating an orthonormal expansion on a transitive
layer, given the constant projection diagonal. -/
theorem projectionBound {ι : Type} (I : Finset ι) (v c : ι → ℝ)
    {D t : ℝ} (hd : ∑ i ∈ I, (v i)^2 = D)
    (hc : ∑ i ∈ I, (c i)^2 ≤ D*t^2) :
    (∑ i ∈ I, v i*c i)^2 ≤ (D*t)^2 := by
  have hd0 : 0 ≤ D := hd ▸ sum_nonneg (fun i _ => sq_nonneg _)
  have h : (∑ i ∈ I, v i*c i)^2 ≤
      (∑ i ∈ I, (v i)^2) * (∑ i ∈ I, (c i)^2) := by
    apply sum_sq_le_sum_mul_sum_of_sq_eq_mul I (fun i _ => sq_nonneg _)
    · exact fun i _ => sq_nonneg _
    · intro i _
      ring
  rw [hd] at h
  have hh := mul_le_mul_of_nonneg_left hc hd0
  linarith

/-- Approximate size normalization, after clearing the scale. -/
theorem compareSquare {x y a b : ℝ} (h : |x-y| ≤ a)
    (hb : |x|+|y| ≤ b) :
    |x^2-y^2| ≤ a*b := by
  rw [sq_sub_sq, abs_mul]
  exact mul_le_mul ((abs_add_le x y).trans hb) h (abs_nonneg _)
    ((add_nonneg (abs_nonneg _) (abs_nonneg _)).trans hb) |>.trans
    (le_of_eq (mul_comm _ _))

/-- A common weighted size implies that the positive high cell has mass. -/
theorem cell {low high rest w cap : ℝ}
    (hl : low ≤ 1/8) (hh : high ≤ cap*w) (hr : rest ≤ 0)
    (ht : 1/4 ≤ low+high+rest) :
    1/8 ≤ cap*w := by
  linarith

/-- Cauchy converts that mass to unweighted probability. -/
theorem probability {ι : Type} (I : Finset ι) (p w : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i)
    {a M : ℝ} (ha : 0 ≤ a) (hm : a ≤ ∑ i ∈ I, p i*w i)
    (hu : ∑ i ∈ I, p i*(w i)^2 ≤ M) :
    a^2 ≤ (∑ i ∈ I, p i)*M := by
  apply le_trans (pow_le_pow_left₀ ha hm 2)
  apply le_trans (supportTest I p w hp le_rfl)
  exact mul_le_mul_of_nonneg_left hu (sum_nonneg hp)

/-- Positive pattern weight is too small after tilting the first score.
a and b are the positive and negative masses of its signed mean. -/
theorem missedCell {a b : ℝ} (ha : a ≤ 13/10) (hn : a - b ≤ -(17/10)) :
    8*a < 3*(a+b) := by
  linarith

#print axioms supportTest
#print axioms projectionBound
#print axioms compareSquare
#print axioms cell
#print axioms probability
#print axioms missedCell
end PatternTails
