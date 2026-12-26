import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite steps for the integral packing and its residual groups. -/
namespace IntegralPacking
open Finset
noncomputable section

/-- Keeping one copy per occupied word in (5). -/
theorem keep (k : ℕ) :
    (k : ℝ) = (if k = 0 then 0 else 1) + max ((k : ℝ) - 1) 0 := by
  by_cases h : k = 0
  · simp [h]
  have h1 : 1 ≤ (k : ℝ) := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr h
  rw [if_neg h, max_eq_left (by linarith : 0 ≤ (k : ℝ) - 1)]
  ring

/-- A cap on every high hit limits the total deletions needed for disjointness. -/
theorem collision {X : Type*} (C : Finset X) (p : X → ℕ) (Q : X → ℝ) (h δ : ℝ)
    (h0 : 0 ≤ h) (d0 : 0 ≤ δ)
    (paid : ∀ x ∈ C, (1-δ)*h*(p x : ℝ) ≤ Q x) :
    (1-δ)*h*(∑ x ∈ C, max ((p x : ℝ)-1) 0) ≤
    (∑ x ∈ C, max (Q x-h) 0) + C.card * (δ*h) := by
  rw [mul_sum, ← nsmul_eq_mul, ← sum_const, ← sum_add_distrib]
  apply sum_le_sum
  intro x hx
  rcases le_total ((p x : ℝ) - 1) 0 with a | a
  · rw [max_eq_right a, mul_zero]
    exact add_nonneg (le_max_right _ _) (mul_nonneg d0 h0)
  rw [max_eq_left a]
  linarith only [paid x hx, le_max_left (Q x-h) 0]

/-- The light mass outside its largest partner from the paired estimate.
The variables x, y and z are the three light masses. -/
theorem partner (a b x y z D h : ℝ)
    (x0 : 0 ≤ x) (y0 : 0 ≤ y) (z0 : 0 ≤ z)
    (xx : y ≤ x) (xz : z ≤ x)
    (eq : b = x+y+z)
    (pair : a^2-(x^2+y^2+z^2) ≤ D^2+2*h*a) :
    b*(b-x) ≤ 2*b*max (b-a) 0 + D^2 + 2*h*a := by
  have b0 : 0 ≤ b := by linarith
  have dom : x^2+y^2+z^2 ≤ b*x := by
    rw [eq]
    nlinarith only [mul_le_mul_of_nonneg_left xx y0, mul_le_mul_of_nonneg_left xz z0]
  have quad : b^2-a^2 ≤ 2*b*max (b-a) 0 := by
    rcases le_total a b with u | u
    · rw [max_eq_left (by linarith : 0 ≤ b-a)]
      nlinarith only [sq_nonneg (b-a)]
    rw [max_eq_right (by linarith : b-a ≤ 0)]
    nlinarith only [pow_le_pow_left₀ b0 u 2]
  linarith only [pair, dom, quad]

/-- Matching on a partition in (7), with slack for other cells and overshoot. -/
theorem matchPieces {X : Type*} (B : Finset X)
    (heavy light price error : X → ℝ)
    (nonneg : ∀ x ∈ B, 0 ≤ price x + error x)
    (localHit : ∀ x ∈ B, heavy x - light x ≤ price x + error x) :
    ∑ x ∈ B, |heavy x - light x| ≤
      2*((∑ x ∈ B, price x)+(∑ x ∈ B, error x)) -
        ((∑ x ∈ B, heavy x)-(∑ x ∈ B, light x)) := by
  rw [← sum_add_distrib, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_le_sum
  intro x hx
  rw [abs_le]
  constructor <;> linarith only [nonneg x hx, localHit x hx]

end
end IntegralPacking
#print axioms IntegralPacking.keep
#print axioms IntegralPacking.collision
#print axioms IntegralPacking.partner
#print axioms IntegralPacking.matchPieces
