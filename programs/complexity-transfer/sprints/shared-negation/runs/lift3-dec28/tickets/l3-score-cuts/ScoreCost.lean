import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace ScoreCost

/-- No independence or common cut is assumed in summing the tail costs. -/
theorem sumLoss {I : Type*} (s : Finset I) (u v cost : I → ℝ)
    (t ε : ℝ) (bound : ∀ i ∈ s, t * (u i - v i - ε) ≤ cost i) :
    t * ((∑ i ∈ s, u i) - (∑ i ∈ s, v i) - s.card * ε) ≤ ∑ i ∈ s, cost i := by
  have h := sum_le_sum bound
  rw [← mul_sum, sum_sub_distrib, sum_sub_distrib] at h
  simpa using h

/-- Averaged predictions on hits give the same lower bound. -/
theorem paidExcess (u c cost t δ err : ℝ) (pos : 0 ≤ t) (gap : c + δ ≤ u)
    (tail : t * (u - c - err) ≤ cost) :
    t * (δ - err) ≤ cost := by
  exact le_trans (mul_le_mul_of_nonneg_left (by linarith) pos) tail

/-- Clearing a unit gap after two independent approximations. -/
theorem stepMargin (q p a b : ℝ) (qa : |q-a| ≤ 1/8) (pb : |p-b| ≤ 1/8) :
    (p+1 ≤ q → 1/4 ≤ a-b-1/2) ∧ (q ≤ p → a-b-1/2 ≤ -(1/4)) := by
  obtain ⟨l,r⟩ := abs_le.mp qa
  obtain ⟨l',r'⟩ := abs_le.mp pb
  constructor <;> intro h <;> linarith

/-- A normalized signed combination of product events needs at least one
    large discrepancy if the two means have opposite margins. -/
theorem combination {I : Type*} (s : Finset I) (w x y : I → ℝ)
    (δ ε : ℝ) (ep : 0 ≤ ε)
    (norm : (∑ i ∈ s, |w i|) ≤ 1)
    (pos : δ ≤ ∑ i ∈ s, w i * x i)
    (neg : (∑ i ∈ s, w i * y i) ≤ -δ)
    (small : ∀ i ∈ s, |x i - y i| ≤ ε) :
    2 * δ ≤ ε := by
  have h : (∑ i ∈ s, (w i*x i - w i*y i)) ≤ ∑ i ∈ s, |w i| * ε := by
    apply sum_le_sum
    intro i hi
    rw [← mul_sub]
    exact le_trans (le_abs_self _) (by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (small i hi) (abs_nonneg _))
  rw [sum_sub_distrib, ← sum_mul] at h
  linarith only [pos, neg, h, mul_le_mul_of_nonneg_right norm ep]

/-- Strict comparisons survive low digits on either end. -/
theorem scaled (Q K m x y a b : ℕ) (q : K < Q) (active : 0 < m)
    (small : a ≤ K) (lt : x < y) : Q*m*x+a < Q*m*y+b := by
  have h : K < Q*m := lt_of_lt_of_le q (by simpa using Nat.mul_le_mul_left Q active)
  have h' := Nat.mul_le_mul_left (Q*m) (show x+1 ≤ y by omega)
  rw [Nat.mul_add, Nat.mul_one] at h'
  omega

/-- Within one flag band every new conflict contains the lifted old cut. -/
theorem liftHit (Q K m x y p a b base : ℕ) (q : K < Q) (active : 0 < m)
    (small : a ≤ K) (lo : x < p) (hi : p ≤ y) :
    base+(Q*m*x+a) < base+Q*m*p ∧ base+Q*m*p ≤ base+(Q*m*y+b) := by
  have h := scaled Q K m x p a 0 q active small lo
  have h' := Nat.mul_le_mul_left (Q*m) hi
  omega

/-- Adding flag-indexed diagonal offsets to the two scores restores a
    fixed baseline on negatives, even when the active multiplicity changes. -/
theorem correction (Q H l u c : ℕ) (hl : l ≤ H) (hu : u ≤ H) :
    Q*(H-l+u)*c + Q*c*(l+(H-u)) = 2*Q*H*c := by
  have h : H-l+u+(l+(H-u)) = 2*H := by omega
  calc
    _ = Q*c*(H-l+u+(l+(H-u))) := by ring
    _ = _ := by rw [h]; ring

theorem central (H l u : ℕ) (hl : l ≤ H) :
    H-l+u = 0 ↔ l = H ∧ u = 0 := by omega

/-- One trigger and a disjoint baseline give the exact slice score. -/
theorem moving {I : Type*} [DecidableEq I] (s : Finset I) (j : I)
    (f : I → ℕ) (bit : ℕ) (hj : j ∈ s) (disjoint : f j = 0) :
    (∑ i ∈ s, if i = j then bit else f i) = (∑ i ∈ s, f i) + bit := by
  have term (i : I) :
      (if i = j then bit else f i) = f i + (if i = j then bit else 0) := by
    by_cases h : i = j <;> simp [h,disjoint]
  simp_rw [term]
  rw [sum_add_distrib]
  simp [hj]

#print axioms sumLoss
#print axioms paidExcess
#print axioms stepMargin
#print axioms combination
#print axioms scaled
#print axioms liftHit
#print axioms correction
#print axioms central
#print axioms moving
end ScoreCost
