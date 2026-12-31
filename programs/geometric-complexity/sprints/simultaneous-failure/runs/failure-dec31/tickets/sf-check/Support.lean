import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The support comparisons for the signed dual. All price tables are finite. -/

namespace PanelCheck
open Finset

variable {W I B X J : Type*} [Fintype W] [Fintype I] [Fintype B]

def pair (f v : W → ℝ) : ℝ := ∑ w, f w * v w

/-- Columns of c and q give the price evaluations of the two lists of points.
At each label b, take x b maximizing the signed evaluation and j b arbitrary
(in particular a maximizer). The dual objective is evaluated at own b.
No order assumption on f, and no common maximizer across labels, is used. -/
theorem support (U : W → I → ℝ) (t : X → J → I → ℝ)
    (c : X → W → ℝ) (q : J → W → ℝ) (hC hQ π : W → ℝ)
    (f : B → W → ℝ) (own x : B → X) (j : B → J) (E : ℝ)
    (hT : ∀ a l w, (∑ i, U w i * t a l i) = hC w + hQ w - c a w - q l w)
    (ht : ∀ a l i, 0 ≤ t a l i)
    (hpos : ∀ b i, 0 ≤ ∑ w, f b w * U w i)
    (hsum : ∀ w, ∑ b, f b w = π w)
    (hbase : pair π hC = 0)
    (hobj : E = -(∑ b, ∑ w, f b w * (hC w - c (own b) w)))
    (hwin : ∀ b a, pair (f b) (c a) ≤ pair (f b) (c (x b))) :
    (∑ b, pair (f b) (c (x b))) ≤ pair π hQ - (∑ b, pair (f b) (q (j b))) ∧
    E ≤ ∑ b, pair (f b) (c (x b)) := by
  have total (v : W → ℝ) : ∑ b, pair (f b) v = pair π v := by
    unfold pair
    rw [sum_comm]
    simp_rw [← sum_mul, hsum]
  constructor
  · have gap (b : B) : 0 ≤ pair (f b) hC + pair (f b) hQ -
        pair (f b) (c (x b)) - pair (f b) (q (j b)) := by
      calc
        _ ≤ ∑ i, (∑ w, f b w * U w i) * t (x b) (j b) i :=
          sum_nonneg fun i _ => mul_nonneg (hpos b i) (ht _ _ i)
        _ = _ := by
          unfold pair
          simp_rw [sum_mul, mul_assoc]
          rw [sum_comm]
          simp_rw [← mul_sum, hT, mul_sub, mul_add, sum_sub_distrib, sum_add_distrib]
    have h := sum_nonneg (s := univ) fun b _ => gap b
    rw [sum_sub_distrib, sum_sub_distrib, sum_add_distrib, total, total, hbase] at h
    linarith only [h]
  · have cost (b : B) : (∑ w, f b w * (hC w - c (own b) w)) =
        pair (f b) hC - pair (f b) (c (own b)) := by
      simp only [pair, mul_sub, sum_sub_distrib]
    simp_rw [hobj, cost, sum_sub_distrib, total, hbase, zero_sub, neg_neg]
    exact sum_le_sum fun b _ => hwin b (own b)

#print axioms PanelCheck.support

end PanelCheck
