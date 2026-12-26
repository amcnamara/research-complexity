import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! An independent sign test. The two assignments within each pair of slots
are averaged before estimating their magnitude. For a uniform assignment
the index of a fiber is the ordered pair of rows in the next two slots. -/

namespace PairTest
open Finset

theorem switched (x y : ℝ) (bad : Prop) [Decidable bad] (hop : bad → x*y ≤ 0) :
    ((x+y)/2)^2 ≤ (if bad then (1:ℝ)/2 else 1) * ((x^2+y^2)/2) := by
  split
  · rename_i h
    linarith only [hop h]
  · nlinarith only [sq_nonneg (x-y)]

variable {X I : Type*} [Fintype X] [Fintype I] [DecidableEq I]

noncomputable def weight (key : X → I) (w : X → ℝ) (i : I) :=
  ∑ x, if key x = i then w x else 0

theorem total (key : X → I) (w : X → ℝ) :
    ∑ i, weight key w i = ∑ x, w x := by
  unfold weight
  rw [sum_comm]
  simp

omit [Fintype I] in
/-- A bijection forcing the next pair of rows can affect at most two
earlier disjoint pairs. Each changed factor can fall by a factor of two. -/
theorem compare (key : X → I) (w : X → ℝ) (hw : ∀ x, 0 ≤ w x)
    {i j : I} (f : X ≃ X) (target : ∀ x, key x = i → key (f x) = j)
    (loss : ∀ x, key x = i → w x ≤ 4*w (f x)) :
    weight key w i ≤ 4 * weight key w j := by
  unfold weight
  rw [← Equiv.sum_comp f (fun x => if key x = j then w x else 0), mul_sum]
  refine sum_le_sum fun x _ => ?_
  by_cases hi : key x = i
  · rw [if_pos hi, if_pos (target x hi)]
    exact loss x hi
  · rw [if_neg hi]
    split
    · exact mul_nonneg (by norm_num) (hw _)
    · simp

/-- If the uniform frequency of a mismatch is p, the next half penalty
retains at most 1-p/8 of the previous total, with arbitrary dependence. -/
theorem penalty (key : X → I) (w : X → ℝ) (bad : Finset I)
    (h : ∀ i j, weight key w i ≤ 4 * weight key w j) :
    (Fintype.card I : ℝ) * (∑ x, if key x ∈ bad then w x / 2 else w x) ≤
      (Fintype.card I - (bad.card : ℝ)/8) * ∑ x, w x := by
  have hf (j : I) : (∑ x, w x) ≤ (Fintype.card I : ℝ) * (4*weight key w j) := by
    rw [← total key w]
    simpa using sum_le_sum (s := univ) fun i _ => h i j
  have ha := sum_le_sum (s := bad) fun j _ => hf j
  rw [sum_const, nsmul_eq_mul, ← mul_sum, ← mul_sum] at ha
  have he : (∑ x, if key x ∈ bad then w x / 2 else w x) =
      (∑ x, w x) - (∑ j ∈ bad, weight key w j)/2 := by
    unfold weight
    rw [sum_comm (s := bad), Finset.sum_div, ← sum_sub_distrib]
    refine sum_congr rfl fun x _ => ?_
    by_cases hx : key x ∈ bad <;> simp [hx]
    ring
  rw [he]
  linarith only [ha]

/-- Exact disagreement probability on two distinct draws versus the
minority fraction, in a form without divisions. -/
theorem minority {s D : ℝ} (hs : 0 ≤ s) (h : 2*s ≤ D) :
    s*(D-1) ≤ 2*s*(D-s) := by
  nlinarith only [mul_le_mul_of_nonneg_left h hs, hs]

#print axioms switched
#print axioms compare
#print axioms penalty
#print axioms minority

end PairTest
