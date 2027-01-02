import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenFrequency
open Finset

-- Conditional on avoiding the prefix. The final event has mass a.
theorem nextHit (a good : ℝ) (h : 2*good ≥ 1) (bad : good ≤ a/4 + (1-a)) :
    1/3 ≤ 1-a := by linarith

-- Averaging over a common design and an independent list of draws.
theorem exceptional (I J : Finset ℕ) (w z : ℕ → ℝ) (a : ℕ → ℕ → ℝ) (t p : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hz : ∀ j ∈ J, 0 ≤ z j) (norm : ∑ j ∈ J, z j = 1)
    (hit : ∀ i ∈ I, t ≤ ∑ j ∈ J, z j * a i j)
    (cover : ∀ j ∈ J, (∑ i ∈ I, w i * a i j) ≤ p) :
    (∑ i ∈ I, w i)*t ≤ p := by
  calc
    _ ≤ ∑ i ∈ I, w i * ∑ j ∈ J, z j * a i j := by
      rw [sum_mul]
      exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hit i hi) (hw i hi)
    _ = ∑ j ∈ J, z j * ∑ i ∈ I, w i * a i j := by
      simp_rw [mul_sum]
      rw [sum_comm (s := I)]
      exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => by ring
    _ ≤ ∑ j ∈ J, z j * p :=
      sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (cover j hj) (hz j hj)
    _ = p := by rw [← sum_mul, norm, one_mul]

-- The penalty for a second hit suffices for a lower bound on one hit.
theorem multiple (j : ℝ) (h : 2 ≤ j) : j - j*(j-1) ≤ 0 := by nlinarith

-- Simultaneous floor after losing the collision term.
theorem floor (m z zₓ b q qₓ : ℝ) (hm : 0 ≤ m) (h : 16*z ≤ 17*m)
    (hx : 7*m ≤ 16*zₓ) (hb : 16*b ≤ m)
    (up : q ≤ z) (lo : zₓ - b ≤ qₓ) : q ≤ 4*qₓ := by linarith

-- Reweighting the inside and total masses by different permitted factors.
theorem stable (p q r s : ℝ) (h : q ≤ 4*p) (hp : p ≤ 2*r) (hq : 2*s ≤ 3*q) :
    s ≤ 12*r := by linarith

#print axioms nextHit
#print axioms exceptional
#print axioms multiple
#print axioms floor
#print axioms stable
end HiddenFrequency
