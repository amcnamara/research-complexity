import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RandomHint

/-- Aggregate the local supporting test. H and D are binary entropy and
divergence values, s the directional derivative. -/
theorem aggregate {I : Type} [Fintype I] (w q H D c s : I → ℝ)
    (p ρ h slope R t : ℝ) (hw : ∀ i, 0 ≤ w i)
    (mass : ∑ i, w i = 1) (mean : ∑ i, w i * q i = ρ)
    (cancel : ∑ i, w i * (q i * s i) = 0)
    (entropy : ∀ i, D i = h + (q i-p) * slope - H i)
    (support : ∀ i, R - t * D i + q i / p * s i ≤ c i) :
    R - t * (h + (ρ-p) * slope) ≤ ∑ i, w i * (c i - t * H i) := by
  calc
    _ = ∑ i, (w i * (R - t*h + t*p*slope) -
        (w i * q i)*(t*slope) + w i * (q i * s i) * p⁻¹) := by
      rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul,
        ← Finset.sum_mul, ← Finset.sum_mul, mass, mean, cancel]
      ring
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      have hs := support i
      rw [entropy i] at hs
      convert mul_le_mul_of_nonneg_left (sub_le_sub_right hs (t*H i)) (hw i) using 1
      ring

/-- Insert a test atom, maintaining the requested row by an opposite shift. -/
theorem compensate (z B W a q : ℝ) (h : 0 < a-z*q) :
    (a-z*q)*(B + z*q/(a-z*q)*(B-W)) + z*q*W = a*B := by
  field_simp
  ring

/-- The binary erasure optimum solves this stationary equation, after
    clearing denominators. -/
theorem optimum (v d ρ p : ℝ) (mix : v = ρ*p+(1-ρ)*d)
    (stationary : 2*d*(1-v) = v*(1-d)) :
    v^2-(1+ρ+ρ*p)*v + 2*ρ*p = 0 := by
  have hh : d*(2-v) = v := by linarith
  linear_combination (v-2)*mix - (1-ρ)*hh

#print axioms aggregate
#print axioms compensate
#print axioms optimum
end RandomHint
