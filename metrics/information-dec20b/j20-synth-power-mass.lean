import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PowerMass
open Finset

-- Scaled telescoping differences for the ordinary and mass-weighted tails.
theorem tails (k g u v : ℝ) (h : (k+1+g)*v = (k-g)*u) :
    (k+g)*u - (k+1+g)*v = 2*g*u ∧
    k*(k-1)*((k+g)*u) - (k+1)*k*((k+1+g)*v) = (2*g-2)*k^2*u := by
  rw [h]
  constructor <;> ring

-- The two nonconstant coefficients of T_k(1-2x).
def lin (k : ℝ) : ℝ := -2*k^2
noncomputable def quad (k : ℝ) : ℝ := (2/3)*k^2*(k^2-1)

theorem recurrence (k : ℝ) :
    lin (k+2) = 2*lin (k+1) - 4 - lin k ∧
    quad (k+2) = 2*quad (k+1) - 4*lin (k+1) - quad k := by
  unfold lin quad
  constructor <;> ring

-- The aggregate bound applies to any selected subset of cells.
theorem mass {ι : Type*} (s : Finset ι) (p e : ι → ℝ) (a b : ℝ)
    (hb : 0 ≤ b) (hm : ∑ i ∈ s, p i ≤ 1)
    (hu : ∀ i ∈ s, |e i| ≤ a) (hw : ∀ i ∈ s, |e i| ≤ b*p i) :
    |∑ i ∈ s, e i| ≤ min ((s.card:ℝ)*a) b := by
  apply le_trans (abs_sum_le_sum_abs _ _)
  apply le_min
  · simpa using sum_le_sum hu
  · have h := sum_le_sum hw
    rw [← mul_sum] at h
    exact h.trans (by simpa using mul_le_mul_of_nonneg_left hm hb)

-- Null cell with orthogonal power products. Keep the second-degree term.
theorem nullTerm {ι : Type*} (s : Finset ι) (w a z : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (h : ∑ i ∈ s, w i*z i*a i = 0)
    (b v : ℝ) (hv : ∑ i ∈ s, w i*z i^2 = v^2) :
    b^2 * v^2 ≤ ∑ i ∈ s, w i*(a i+b*z i)^2 := by
  have he : ∑ i ∈ s, w i*(a i+b*z i)^2 =
      (∑ i ∈ s, w i*a i^2) + 2*b*(∑ i ∈ s, w i*z i*a i) +
        b^2*(∑ i ∈ s, w i*z i^2) := by
    simp only [mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    ring
  rw [he, h, hv, mul_zero, add_zero]
  exact le_add_of_nonneg_left (sum_nonneg (fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)))

#print axioms tails
#print axioms recurrence
#print axioms mass
#print axioms nullTerm
end PowerMass
