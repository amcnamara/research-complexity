import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace WeakCap

/-- Uniform code coset sum from weighted translations of an information set.
The restriction hypothesis is a separate bijection to all binary projections. -/
theorem averageCoset {C T : Type} [Fintype C] [Fintype T]
    (weight : T → ℝ) (wt : C → ℝ) (part : C → T → ℝ)
    (r a bound : ℝ) (hr : 0 < r)
    (pos : ∀ t, 0 ≤ weight t) (mass : ∑ t, weight t = 1)
    (average : ∀ c, ∑ t, weight t * part c t = r * wt c)
    (restriction : ∀ t, ∑ c, Real.exp ((-a/r)*part c t) ≤ bound) :
    ∑ c, Real.exp (-a*wt c) ≤ bound := by
  have each (c : C) : Real.exp (-a*wt c) ≤
      ∑ t, weight t * Real.exp ((-a/r)*part c t) := by
    have j := convexOn_exp.map_sum_le (t := univ) (w := weight)
      (p := fun t => (-a/r)*part c t) (fun t _ => pos t) mass
      (fun _ _ => Set.mem_univ _)
    simp only [smul_eq_mul] at j
    have h : (∑ t, weight t * (-a/r * part c t)) = -a * wt c := by
      simp_rw [mul_left_comm (weight _) (-a/r)]
      rw [← Finset.mul_sum, average c, ← mul_assoc, div_mul_cancel₀ _ hr.ne']
    rw [h] at j
    exact j
  refine (sum_le_sum fun c _ => each c).trans ?_
  rw [Finset.sum_comm]
  calc
    _ ≤ ∑ t, weight t * bound := by
      refine sum_le_sum fun t _ => ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (restriction t) (pos t)
    _ = bound := by rw [← sum_mul, mass, one_mul]

/-- A high differing Gray bit requires a large coordinate.
The argument applies to negative residues as well. -/
theorem gray (x r : ℤ)
    (middle : r ≤ x % (4*r) ∧ x % (4*r) < 3*r) :
    r ≤ |x| := by
  by_contra! h
  obtain ⟨lo, hi⟩ := abs_lt.mp h
  by_cases hx : 0 ≤ x
  · have e : x % (4*r) = x := Int.emod_eq_of_lt hx (by omega)
    omega
  · have e : (x+4*r) % (4*r) = x+4*r := Int.emod_eq_of_lt (by omega) (by omega)
    simp only [Int.add_emod, Int.emod_self, add_zero, Int.emod_emod] at e
    omega

#print axioms averageCoset
#print axioms gray
end WeakCap
