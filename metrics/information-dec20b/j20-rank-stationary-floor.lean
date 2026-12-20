import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace StationaryFloor

section
variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Every observed normalization inherits an interior margin.
    t is the unobserved block row, a is the minimum observation
    weight, p is observed probability, z the normalized result. -/
theorem inheritMargin (C : V → Prop)
    (add : ∀ {x y}, C x → C y → C (x+y))
    (scale : ∀ {r : ℝ} {x}, 0 ≤ r → C x → C (r • x))
    (p a : ℝ) (z t h : V)
    (ha : 0 ≤ a) (hp : p ≤ 1) (hz : C z)
    (obs : C (p • z - a • t)) (skip : C (t + (1/4 : ℝ) • h)) :
    C (z + (a/4) • h) := by
  have h₁ := add (add obs (scale ha skip)) (scale (sub_nonneg.mpr hp) hz)
  rw [show p • z - a • t + a • (t + (1 / 4 : ℝ) • h) + (1 - p) • z =
    z + (a/4) • h by module] at h₁
  exact h₁

/-- Support test at a point of the inner parallel body. -/
theorem supportNet (K S B : V → Prop) (z : V) (b : ℝ)
    (margin : ∀ h, B h → K (z + b • h))
    (net : ∀ y, K y → ∃ x u, S x ∧ B u ∧ y = x + b • u)
    (hb : 0 ≤ b) (f : V →ₗ[ℝ] ℝ) (h : V) (hh : B h)
    (hmax : ∀ u, B u → f u ≤ f h) :
    ∃ x, S x ∧ f z ≤ f x := by
  obtain ⟨x, u, hx, hu, eq⟩ := net _ (margin h hh)
  have hi := congrArg f eq
  simp only [map_add, map_smul, smul_eq_mul] at hi
  exact ⟨x, hx, by linarith only [hi, mul_le_mul_of_nonneg_left (hmax u hu) hb]⟩
end

open Finset

/-- Fixed hidden distribution projected onto any future coordinate.
    a is the hidden transition, v the row evaluation, t its update. -/
theorem stationaryMean {ι : Type*} [Fintype ι]
    (p t v : ι → ℝ) (a : ι → ι → ℝ)
    (fixed : ∀ j, ∑ i, p i * a i j = p j)
    (law : ∀ i, ∑ j, a i j * v j = t i) :
    ∑ i, p i * t i = ∑ i, p i * v i := by
  calc
    _ = ∑ i, ∑ j, p i * a i j * v j := by
      simp only [← law, mul_sum, mul_assoc]
    _ = _ := by rw [sum_comm]; simp only [← sum_mul, fixed]

/-- Relative comparison for the entire observed suffix after
    paying the lower cost at the leading block. -/
theorem suffix (v tail out c : ℝ) (h : v ≤ tail) (hc : 0 ≤ c)
    (hs : 0 ≤ out - c*tail) : c*v ≤ out := by
  exact le_trans (mul_le_mul_of_nonneg_left h hc) (sub_nonneg.mp hs)

#print axioms inheritMargin
#print axioms supportNet
#print axioms stationaryMean
#print axioms suffix

end StationaryFloor
