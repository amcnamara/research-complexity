import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceDirections
open Finset

/-- Inserting one label into two exact partitions recovers the
entry at a subset label from the entries at its states. -/
theorem subsetRow {ι : Type*} (allStates subset outside : Finset ι)
    (entry : ι → ℝ) (a b : ℝ)
    (sum : ∑ i ∈ allStates, entry i =
      (∑ i ∈ subset, entry i) + ∑ i ∈ outside, entry i)
    (first : ∑ i ∈ allStates, entry i = a)
    (second : b + ∑ i ∈ outside, entry i = a) :
    b = ∑ i ∈ subset, entry i := by
  linarith

/-- A pin with two disjoint indicator functions has one or two hits. -/
theorem disjoint (c p i j pi pj ij : ℝ)
    (pin : c - p = 0) (l : c - p - i + pi = 0)
    (r : c - p - j + pj = 0)
    (triple : c - p - i - j + pi + pj + ij = 0) :
    ij = 0 := by linarith

/-- Off-diagonal entries on random labels are a bilinear restriction
of the same matrix on states, since each row sums over its states. -/
theorem bilinear {ι : Type*} (S T : Finset ι)
    (C : ι → ι → ℝ) (B : ι → ℝ) (b : ℝ)
    (one : b = ∑ i ∈ S, B i)
    (two : ∀ i ∈ S, B i = ∑ j ∈ T, C i j) :
    b = ∑ i ∈ S, ∑ j ∈ T, C i j := by
  exact one.trans (sum_congr rfl two)

/-- Holding every other bit fixed, one of the two alternatives must
escape the kernel whenever the corresponding coefficient is nonzero. -/
theorem flip (b v : ℝ) (h : v ≠ 0) : b ≠ 0 ∨ b + v ≠ 0 := by
  by_cases h0 : b = 0
  · right
    simpa only [h0, zero_add] using h
  exact Or.inl h0

/-- Exponential moment update on an arbitrary prefix, including a
prefix at which the desired number of increments was already reached. -/
theorem contract (w p q : ℝ) (pos : 0 ≤ w) (prob : p ≤ q) :
    (1-q)*w + q*(w/2) ≤ (1-p/2)*w := by
  nlinarith [mul_le_mul_of_nonneg_right prob pos]

/-- Interior slack at one optimizer allows both signs of a local
change. Its reading must vanish. -/
theorem zeroAtWin (h z t : ℝ) (ht : 0 < t) (plus : h+t*z ≤ h)
    (minus : h-t*z ≤ h) : z = 0 := by
  exact (mul_eq_zero.mp (show t*z = 0 by linarith)).resolve_left ht.ne'

/-- A weighted cover at each of v fixed vertices can pay at most the
sum of their rectangle capacities on the disjoint pairs. -/
theorem unionCharge {ι : Type*} [Fintype ι] (n : ι → ℝ) (cost cap mass : ℝ)
    (cover : mass ≤ ∑ i, n i) (bound : ∀ i, n i ≤ cost*cap) :
    mass ≤ (Fintype.card ι : ℝ)*(cost*cap) := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => bound i)
  simpa using cover.trans h

#print axioms subsetRow
#print axioms disjoint
#print axioms bilinear
#print axioms flip
#print axioms contract
#print axioms zeroAtWin
#print axioms unionCharge

end PriceDirections
