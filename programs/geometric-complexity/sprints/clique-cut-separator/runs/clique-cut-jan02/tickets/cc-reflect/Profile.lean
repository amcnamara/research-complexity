import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReflectProfile
open Finset

/-- On opposite digit parities, both cases for the extra low bit
give exactly the same affine extension in the decoded coordinate. -/
theorem opposite (m n u v : ℝ) :
    (m*(u-v)+u) + n*(v-u) = ((u-v)*(2*m+1-2*n) + (u+v))/2 ∧
    m*(u-v) + (n*(v-u)+v) = ((u-v)*(2*m-(2*n+1)) + (u+v))/2 := by
  constructor <;> ring

/-- Clipping a negative direction by a small movement into a simplex.
p and q are scalar linear readings at a bad point and a adjusted basis average. -/
theorem roundLoss (p q err r t : ℝ) (ht' : t ≤ 1)
    (bad : p < -r) (move : t*(q+r) ≤ r/4) (small : err ≤ r/4)
    (hr : 0 < r) : (1-t)*p+t*q+err < 0 := by
  nlinarith [mul_le_mul_of_nonneg_left bad.le (sub_nonneg.mpr ht')]

/-- The coefficient of the probe vertices remaining in the rounded point.
A floor error is nonpositive, so only the non-base coefficients are at risk. -/
theorem roundWeights {I : Type*} (s : Finset I) (a e : I → ℝ) (b h t : ℝ)
    (ha : ∀ i ∈ s, h ≤ a i) (he : ∀ i ∈ s, -h ≤ e i ∧ e i ≤ 0)
    (hb : 0 ≤ b) (cap : b + ∑ i ∈ s, a i = t) :
    (∀ i ∈ s, 0 ≤ a i + e i) ∧ 0 ≤ b - ∑ i ∈ s, e i ∧
    b - ∑ i ∈ s, e i + ∑ i ∈ s, (a i + e i) = t := by
  refine ⟨fun i hi => ?_,?_,?_⟩
  · linarith [ha i hi,(he i hi).1]
  · have hs : ∑ i ∈ s, e i ≤ 0 := Finset.sum_nonpos (fun i hi => (he i hi).2)
    linarith
  · rw [sum_add_distrib]
    linarith

/-- A single product cannot carry two large chosen entries when their
cross has to include a tiny entry. -/
theorem cross (a b c d h u v : ℝ) (na : 0 ≤ a) (nb : 0 ≤ b)
    (nc : 0 ≤ c) (nd : 0 ≤ d) (hh : 0 ≤ h)
    (large : h ≤ a*b) (other : h ≤ c*d)
    (small : a*d ≤ u) (bounded : c*b ≤ v) (gap : u*v < h*h) : False := by
  have l := mul_le_mul large other hh (mul_nonneg na nb)
  have r := mul_le_mul small bounded (mul_nonneg nc nb) ((mul_nonneg na nd).trans small)
  exact (not_lt.mpr (l.trans (by convert r using 1; ring))) gap

#print axioms opposite
#print axioms roundLoss
#print axioms roundWeights
#print axioms cross
end ReflectProfile
