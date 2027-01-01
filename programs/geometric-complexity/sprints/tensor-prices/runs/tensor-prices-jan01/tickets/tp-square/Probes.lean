import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Ring

/- Sparse perturbations of vectors of given bilinear square. -/
namespace SquareProbes
open Finset
variable {K : Type*} [Field K]

/-- In a Boolean patch expansion, a nonzero value is detected by a small patch. -/
theorem small_patch {I : Type*} [Fintype I] (D : ℕ) (c : Finset I → K)
    (hs : ∀ u : Finset I, D < u.card → c u = 0)
    (h : ∑ u ∈ (univ : Finset I).powerset, c u ≠ 0) :
    ∃ s : Finset I, s.card ≤ D ∧ ∑ u ∈ s.powerset, c u ≠ 0 := by
  classical
  by_contra! hn
  have vanish (s : Finset I) : c s = 0 := by
    induction s using Finset.strongInductionOn with
    | _ s ih =>
      by_cases hw : s.card ≤ D
      · have H := hn s hw
        rw [sum_eq_single s] at H
        · exact H
        · intro u hu ne
          exact ih u (Finset.ssubset_iff_subset_ne.mpr ⟨mem_powerset.mp hu, ne⟩)
        · simp
      · exact hs s (lt_of_not_ge hw)
  exact h (sum_eq_zero fun u _ => vanish u)

/-- Orthogonal shear fixing a null direction, in coordinates ab + c.c. -/
theorem shear {J : Type*} [Fintype J] (a b : K) (c s : J → K) :
    a * (b - 2 * (∑ i, c i * s i) - a * ∑ i, s i ^ 2) +
      (∑ i, (c i + a * s i)^2) = a*b + ∑ i, c i ^ 2 := by
  have key : (∑ i, (c i + a * s i)^2) =
      (∑ i, c i^2) + 2*a*(∑ i, c i * s i) + a^2*(∑ i, s i^2) := by
    simp only [mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [key]
  ring

/-- Recover the prescribed first coordinate from the other two. -/
theorem opposite {J : Type*} [Fintype J] (a b d : K) (c t y : J → K)
    (hb : b ≠ 0) (hy : ∀ i, c i + b * t i = y i)
    (hn : a*b + (∑ i, c i ^ 2) = d*b + ∑ i, y i ^ 2) :
    a - 2 * (∑ i, c i * t i) - b * (∑ i, t i ^ 2) = d := by
  apply mul_left_cancel₀ hb
  have e := shear b a c t
  simp_rw [hy] at e
  rw [mul_comm b a, hn, mul_comm d b] at e
  exact add_right_cancel e

open MvPolynomial in
/-- A single parameter value avoids every listed nontrivial test. -/
theorem common_parameters [Infinite K] {I J : Type*} [Fintype J]
    (p : J → MvPolynomial I K) (w : ∀ j, ∃ x, eval x (p j) ≠ 0) :
    ∃ x, ∀ j, eval x (p j) ≠ 0 := by
  classical
  have hn : (∏ j, p j) ≠ 0 := by
    refine prod_ne_zero_iff.mpr ?_
    intro j _
    obtain ⟨x, hx⟩ := w j
    intro h
    exact hx (by rw [h, map_zero])
  obtain ⟨x, hx⟩ : ∃ x, eval x (∏ j, p j) ≠ 0 := by
    by_contra! h
    exact hn (MvPolynomial.funext fun x => by rw [h, map_zero])
  rw [map_prod] at hx
  exact ⟨x, fun j => prod_ne_zero_iff.mp hx j (mem_univ j)⟩

#print axioms small_patch
#print axioms shear
#print axioms opposite
#print axioms common_parameters
end SquareProbes
