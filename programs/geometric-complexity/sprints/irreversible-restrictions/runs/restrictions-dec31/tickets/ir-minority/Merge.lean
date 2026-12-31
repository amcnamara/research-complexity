import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinorityMerge
open Finset
variable {I J : Type*}

def joint (s : Finset J) (a : ℝ) (x : J → ℝ) :=
  a + ∑ j ∈ s, (x j - a)

/-- Recombination at a signed affine operation preserves the constant once. -/
theorem wire (s : Finset J) (T : Finset I) (w a : I → ℝ)
    (b : ℝ) (x : J → I → ℝ) :
    b + ∑ i ∈ T, w i * joint s (a i) (fun j => x j i) =
    joint s (b + ∑ i ∈ T, w i * a i)
      (fun j => b + ∑ i ∈ T, w i * x j i) := by
  unfold joint
  simp_rw [mul_add, mul_sum, mul_sub, add_sub_add_left_eq_sub, ← sum_sub_distrib]
  rw [sum_add_distrib, ← add_assoc, sum_comm (s := T) (t := s)]

/-- One slot owner plus any other probes whose changes commute with that slot. -/
theorem owned [DecidableEq J] (s : Finset J) (j : J) (hj : j ∉ s)
    (g x a : ℝ) (p y : J → ℝ)
    (owner : y j = a * p j)
    (agree : ∀ i ∈ s, y i - x = a * (p i - g)) :
    joint (insert j s) x y = a * joint (insert j s) g p := by
  unfold joint
  rw [sum_insert hj, sum_insert hj, owner, sum_congr rfl agree, ← mul_sum]
  ring

/-- Adding another owner is harmless when the base already takes the slot. -/
theorem extraOwner (p g y x a : ℝ) (owner : y = a*p) (base : x = a*g) :
    y - x = a * (p - g) := by rw [owner, base, mul_sub]

/-- A crossing of a positive base by one increment is inconsistent with
every second nonzero increment if all subcollections have to work. -/
theorem crossing (g x y : ℝ) (pos : 0 < g) (cross : g+x < 0) (other : y ≠ 0) :
    max (g+x+y) 0 ≠ max (g+x) 0 + max (g+y) 0 - max g 0 := by
  rw [max_eq_right cross.le, max_eq_left pos.le]
  intro same
  rcases le_total (g+y) 0 with hy | hy
  · rw [max_eq_right hy] at same
    linarith [le_max_right (g+x+y) 0]
  · rw [max_eq_left hy] at same
    rcases le_total (g+x+y) 0 with hz | hz
    · rw [max_eq_right hz] at same
      exact other (by linarith)
    · rw [max_eq_left hz] at same
      linarith

/-- The adverse sum, not the number of affected probes, controls a
surviving positive-base hinge. The conclusion applies to every subset. -/
theorem headroom (s t : Finset J) (x : J → ℝ) (g : ℝ) (pos : 0 ≤ g)
    (sub : t ⊆ s) (bound : ∑ j ∈ s, max (-(x j)) 0 ≤ g) :
    max (g + ∑ j ∈ t, x j) 0 =
      joint t (max g 0) (fun j => max (g + x j) 0) := by
  have nn : ∀ j ∈ s, 0 ≤ max (-(x j)) 0 := fun j _ => le_max_right _ _
  have each : ∀ i ∈ t, 0 ≤ g + x i := by
    intro i hi
    have h := single_le_sum nn (sub hi)
    linarith [le_max_left (-(x i)) 0]
  have all : -(∑ j ∈ t, x j) ≤ g := by
    rw [← sum_neg_distrib]
    exact (sum_le_sum fun i _ => le_max_left (-(x i)) 0).trans
      ((sum_le_sum_of_subset_of_nonneg sub fun i hi _ => nn i hi).trans bound)
  unfold joint
  rw [max_eq_left (by linarith : 0 ≤ g + ∑ j ∈ t, x j), max_eq_left pos]
  congr 1
  exact sum_congr rfl fun i hi => by dsimp only; rw [max_eq_left (each i hi)]; ring

/-- Any finite distribution on tested subsets. Select one realization
after charging every deleted endpoint and every shared repair. -/
theorem choose (s : Finset I) (p gain charge : I → ℝ) (L : ℝ)
    (nn : ∀ i ∈ s, 0 ≤ p i) (total : ∑ i ∈ s, p i = 1)
    (expected : L ≤ (∑ i ∈ s, p i * gain i) - ∑ i ∈ s, p i * charge i) :
    ∃ i ∈ s, L ≤ gain i - charge i := by
  by_contra! none
  obtain ⟨i, hi, hp⟩ : ∃ i ∈ s, 0 < p i := by
    by_contra! zero
    have := sum_nonpos zero
    linarith
  have h : (∑ j ∈ s, p j * (gain j - charge j)) < ∑ j ∈ s, p j * L :=
    sum_lt_sum (fun j hj => mul_le_mul_of_nonneg_left (none j hj).le (nn j hj))
      ⟨i, hi, mul_lt_mul_of_pos_left (none i hi) hp⟩
  simp_rw [mul_sub] at h
  rw [sum_sub_distrib, ← sum_mul, total] at h
  linarith

#print axioms wire
#print axioms owned
#print axioms extraOwner
#print axioms crossing
#print axioms headroom
#print axioms choose
end MinorityMerge
