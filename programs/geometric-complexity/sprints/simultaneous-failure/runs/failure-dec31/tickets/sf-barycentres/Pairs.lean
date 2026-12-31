import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Barycentres

/-- Averaging a bit pair with its complement keeps the mixed coefficient. -/
theorem complementPair (x y : ℝ) :
    (x*y + (1-x)*(1-y))/2 = 1/2 - (x+y)/2 + x*y := by ring

/-- A target loss with two one-hit zeros and a strictly positive empty
    entry detects the corresponding pair, regardless of its double hit. -/
theorem detects (a b c d : ℝ) (ha : 0 < a) (hb : b = 0)
    (hc : c = 0) (hd : 0 ≤ d) : 0 < d-b-c+a := by linarith

/-- The square has mixed coefficient two on selected pairs. -/
theorem squareMixed (a b : ℝ) :
    (1-a-b)^2 - (1-a)^2 - (1-b)^2 + 1 = 2*a*b := by ring

/-- Independent pair tests require distinct coordinates. X may be the
    active positive rows or the direct sum of both active lists. -/
theorem release {P X : Type*} [Fintype P] [AddCommGroup X] [Module ℝ X]
    [FiniteDimensional ℝ X] (cols : P → X) (read : P → X →ₗ[ℝ] ℝ)
    (diagonal : ∀ i, read i (cols i) = 2)
    (off : ∀ i j, i ≠ j → read i (cols j) = 0) :
    Fintype.card P ≤ Module.finrank ℝ X := by
  have li : LinearIndependent ℝ cols := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    have e := congrArg (read i) hg
    rw [map_sum, Finset.sum_eq_single i] at e
    · rw [map_smul, smul_eq_mul, diagonal, map_zero] at e
      linarith
    · intro j _ hji
      rw [map_smul, off i j hji.symm, smul_zero]
    · simp
  exact li.fintype_card_le_finrank

#print axioms complementPair
#print axioms detects
#print axioms squareMixed
#print axioms release
end Barycentres
