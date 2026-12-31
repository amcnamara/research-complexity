import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace CrossingBlocks

noncomputable def clip (x : ℝ) : ℝ := min 1 (max x 0)

variable {I J : Type}

/-- A threshold event is approximated on each layer by a disjoint
rectangle union. Only the two indicated directions of error are used. -/
theorem rectangles (S : Finset J) (r t : J → ℝ) (p q c δ η : ℝ)
    (hc : 0 ≤ c) (hc' : c ≤ 1) (hd : 0 ≤ δ)
    (hp : p ≤ (∑ j ∈ S, r j) + δ) (hq : (∑ j ∈ S, t j) ≤ q + δ)
    (rect : ∀ j ∈ S, c * r j - t j ≤ η) :
    c * p - q ≤ (#S : ℝ) * η + 2 * δ := by
  have h := sum_le_sum rect
  rw [sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul] at h
  linarith [mul_le_mul_of_nonneg_left hp hc, mul_le_of_le_one_left hd hc']

theorem at_one (S : Finset J) (w : J → ℝ) (h : ∑ j ∈ S, w j = 1) :
    1 ≤ ∑ j ∈ S, clip (w j) := by
  by_cases t : ∃ j ∈ S, 1 ≤ w j
  · obtain ⟨j,hj,hj'⟩ := t
    have hjc : 1 ≤ clip (w j) := le_min le_rfl (hj'.trans (le_max_left _ _))
    exact hjc.trans (single_le_sum (f := fun i => clip (w i))
      (fun i _ => le_min zero_le_one (le_max_right _ _)) hj)
  · push_neg at t
    calc
      1 = ∑ j ∈ S, w j := h.symm
      _ ≤ ∑ j ∈ S, clip (w j) :=
        sum_le_sum fun i hi => le_min (t i hi).le (le_max_left _ _)

theorem at_zero (S : Finset J) (w : J → ℝ) (h : ∑ j ∈ S, w j = 0) :
    ∑ j ∈ S, clip (w j) ≤ ∑ j ∈ S, max (-w j) 0 := by
  have hb (i : J) : clip (w i) ≤ w i + max (-w i) 0 := by
    apply (min_le_right _ _).trans
    apply max_le
    · exact le_add_of_nonneg_right (le_max_right _ _)
    · linarith [le_max_left (-w i) 0]
  have hh := sum_le_sum (s := S) (fun i _ => hb i)
  rwa [sum_add_distrib, h, zero_add] at hh

/-- Transfer any per-block clipped inequality to a lower bound on the
negative part after arbitrary internal cancellations in each block.
The two probability laws may be supported on different finite sets. -/
theorem transfer (U V : Finset I) (S : Finset J) (p q : I → ℝ) (W : I → J → ℝ)
    (c e : ℝ) (hc : 0 ≤ c) (hp : ∀ i ∈ U, 0 ≤ p i) (hq : ∀ i ∈ V, 0 ≤ q i)
    (norm : ∑ i ∈ U, p i = 1)
    (one : ∀ i ∈ U, ∑ j ∈ S, W i j = 1)
    (zero : ∀ i ∈ V, ∑ j ∈ S, W i j = 0)
    (bound : ∀ j ∈ S, c * (∑ i ∈ U, p i * clip (W i j)) -
      (∑ i ∈ V, q i * clip (W i j)) ≤ e) :
    c - (#S : ℝ) * e ≤ ∑ i ∈ V, q i * ∑ j ∈ S, max (-W i j) 0 := by
  have lower : c ≤ c * (∑ j ∈ S, ∑ i ∈ U, p i * clip (W i j)) := by
    rw [sum_comm]
    have h : (∑ i ∈ U, p i) ≤ ∑ i ∈ U, ∑ j ∈ S, p i * clip (W i j) := by
      apply sum_le_sum
      intro i hi
      rw [← mul_sum]
      exact le_mul_of_one_le_right (hp i hi) (at_one S (W i) (one i hi))
    rw [norm] at h
    exact le_mul_of_one_le_right hc h
  have upper : (∑ j ∈ S, ∑ i ∈ V, q i * clip (W i j)) ≤
      ∑ i ∈ V, q i * ∑ j ∈ S, max (-W i j) 0 := by
    rw [sum_comm]
    apply sum_le_sum
    intro i hi
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (at_zero S (W i) (zero i hi)) (hq i hi)
  have h := sum_le_sum bound
  rw [sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul] at h
  linarith

/-- In a two-layer lift with separate inequality sets all negative
products are exactly the lower endpoint products. -/
theorem separated (S : Finset J) (p q : J → ℝ) (hp : ∀ i ∈ S, 0 ≤ p i)
    (hq : ∀ i ∈ S, 0 ≤ q i) (apart : ∀ i ∈ S, p i = 0 ∨ q i = 0) :
    ∑ i ∈ S, max (-(p i - q i)) 0 = ∑ i ∈ S, q i := by
  apply sum_congr rfl
  intro i hi
  rcases apart i hi with h|h
  · rw [h, zero_sub, neg_neg, max_eq_left (hq i hi)]
  · rw [h, sub_zero, max_eq_right (neg_nonpos.mpr (hp i hi))]

/-- Charges that can be erased by mixed blocks are bounded by the
sum of positive terms in just those blocks. -/
theorem after_mixing [DecidableEq J] (S T : Finset J) (p q : J → ℝ)
    (cover : ∀ i ∈ S, i ∉ T → q i = 0) :
    (∑ i ∈ S, q i) - (∑ i ∈ S, if i ∈ T then p i else 0) ≤
      ∑ i ∈ S, max (-(p i - q i)) 0 := by
  rw [← sum_sub_distrib]
  apply sum_le_sum
  intro i hi
  split
  · linarith [le_max_left (-(p i - q i)) 0]
  · rename_i h
    rw [cover i hi h, sub_zero]
    exact le_max_right _ _

#print axioms rectangles
#print axioms at_one
#print axioms at_zero
#print axioms transfer
#print axioms separated
#print axioms after_mixing
end CrossingBlocks
