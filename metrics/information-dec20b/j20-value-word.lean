import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace WordTest
open Finset

variable {X V : Type*} [Fintype X] [Fintype V]

/-- Induction step for product-law TV in unnormalized L1 units.
Here p and s are the left law on the first and remaining coordinates,
and q and t are the corresponding right law. -/
theorem tensor (p q : X → ℝ) (s t : V → ℝ)
    (hp : ∀ i, 0 ≤ p i) (ht : ∀ j, 0 ≤ t j)
    (np : ∑ i, p i = 1) (nt : ∑ j, t j = 1) :
    ∑ i, ∑ j, |p i * s j - q i * t j| ≤
      (∑ i, |p i - q i|) + ∑ j, |s j - t j| := by
  calc
    _ ≤ ∑ i, ∑ j, (|p i - q i| * t j + p i * |s j - t j|) := by
      refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
      rw [show p i * s j - q i * t j =
          (p i - q i) * t j + p i * (s j - t j) by ring]
      apply (abs_add_le _ _).trans
      rw [abs_mul, abs_mul, abs_of_nonneg (hp i), abs_of_nonneg (ht j)]
    _ = _ := by
      simp_rw [sum_add_distrib, ← mul_sum, nt, mul_one, ← sum_mul, np, one_mul]

/-- Extract one state tuple from the joint TV test when the two
state marginals are identical. This loses just its inverse mass. -/
theorem row (w : X → ℝ) (a b : X → V → ℝ)
    (hw : ∀ i, 0 ≤ w i) (i : X) :
    w i * (∑ j, |a i j - b i j|) ≤
      ∑ x, ∑ j, |w x * a x j - w x * b x j| := by
  rw [mul_sum]
  apply le_trans _ (single_le_sum (s := univ)
    (f := fun x => ∑ j, |w x * a x j - w x * b x j|)
    (fun x _ => sum_nonneg fun _ _ => abs_nonneg _) (mem_univ i))
  simp_rw [← mul_sub, abs_mul, abs_of_nonneg (hw i)]
  exact le_rfl

#print axioms tensor
#print axioms row
end WordTest
