import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace SharpClique

/-- Relative trimming loss. No uniform lower bound on Z_ii required. -/
theorem trim {ι : Type} (s : Finset ι) (z w : ι → ℝ)
    (hn : ∀ i ∈ s, 0 ≤ w i) :
    ∑ i ∈ s, z i ≤ (∑ i ∈ s with 4*w i ≤ z i, z i) + 4 * ∑ i ∈ s, w i := by
  rw [Finset.sum_filter, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i hi
  split_ifs with h
  · linarith [hn i hi]
  · linarith

/-- The conditional variance of an entry after unbiased mesh rounding.
The factor u is its fractional part in mesh units. -/
theorem rounding (u h : ℝ) :
    (1-u)*(h*u)^2 + u*(h*(1-u))^2 ≤ h^2/4 := by
  nlinarith [sq_nonneg (h*(u-1/2))]

/-- Trace survives projection even if the off-site norm grows. -/
theorem survives (g h e sig d : ℝ)
    (hg : g ≤ -e) (hs : sig = d+e) (hp : 0 ≤ sig) (hd : d ≤ 2*h) :
    g ≤ 2*h := by
  linarith

#print axioms trim
#print axioms rounding
#print axioms survives
end SharpClique
