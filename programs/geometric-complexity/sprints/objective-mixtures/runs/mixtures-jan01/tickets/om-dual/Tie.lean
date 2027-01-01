import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureTie
open Finset

/-- Pay one centered coordinate from two fixed nonnegative coefficients. -/
theorem band (c r d plus minus : ℝ) (h : c = plus - minus) :
    (r+d)*plus + (r-d)*minus - r*(plus+minus) = d*c := by
  rw [h]
  ring

/-- Outside the band, the mean of all gates pays a constant plus an
    extra term on the zero word. Subtract it from the large reserve. -/
theorem outside (residual K zeroMass marker T : ℝ) :
    (residual+K-zeroMass) + (marker+zeroMass) + (T-K) = residual+marker+T := by
  ring

/-- A negative full pairing forces each essential zero word to have
    strictly positive signed mass. The same argument applies to fiber totals. -/
theorem essential (old residual translation marker localMass : ℝ)
    (ho : 0 ≤ old) (hr : 0 ≤ residual) (ht : 0 ≤ translation)
    (hgate : 0 ≤ marker+localMass)
    (hneg : old+residual+translation+marker < 0) : 0 < localMass := by
  linarith

/-- A mass transfer from one unit-loss word to the zero word has
    nonnegative evaluation on every gate and on the large reserve. -/
theorem pass (u e K : ℝ) (hu : 0 < u) (hu' : u ≤ 1)
    (he : 0 < e) (he' : e ≤ u) (hk : 2 ≤ K) :
    0 ≤ u-e ∧ 0 ≤ u+e-e ∧ 0 ≤ K-u*(1+e) ∧ -e < 0 := by
  have hw : u*(1+e) ≤ 1*(1+e) := mul_le_mul_of_nonneg_right hu' (by linarith)
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- Positive signed masses at every new vertex and no total translation
    loss force the entire new block to tie. -/
theorem all_tied {ι : Type} [Fintype ι] (a : ℝ) (t z : ι → ℝ)
    (ha : 0 ≤ a) (ht : ∀ i, 0 ≤ t i) (hz : ∀ i, 0 < z i)
    (h : a + ∑ i, t i * z i = 0) : ∀ i, t i = 0 := by
  classical
  intro i
  apply le_antisymm _ (ht i)
  by_contra! hh
  have hi := single_le_sum (f := fun j => t j * z j)
    (fun j _ => mul_nonneg (ht j) (hz j).le) (mem_univ i)
  have hs : 0 < ∑ j, t j * z j := (mul_pos hh (hz i)).trans_le hi
  exact (ne_of_gt (add_pos_of_nonneg_of_pos ha hs)) h

/-- Coordinate bounds on a zero-mass block force the signed moment to zero. -/
theorem moment_zero (K m x : ℝ) (hm : m = 0)
    (h1 : 0 ≤ K*m+x) (h2 : 0 ≤ K*m-x) : x = 0 := by
  rw [hm, mul_zero] at h1 h2
  linarith

#print axioms band
#print axioms outside
#print axioms essential
#print axioms pass
#print axioms all_tied
#print axioms moment_zero

end MixtureTie
