import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Superposed
open Finset

-- Conditional measures picking both endpoints, one specified endpoint,
-- or neither. The common denominators for each outside pair are cleared.
theorem otherPair (s : ℝ) :
    (s-2)*(s-3) - 2*(s-2)^2 + (s-2)*(s-1) = 0 := by ring

-- Every slot charges its singleton sum except u times its mass to close pairs.
theorem totalPrice (I : Finset ℕ) (H Z a : ℕ → ℝ) (u s z : ℝ)
    (localPrice : ∀ i ∈ I, H i ≤ u*a i + Z i)
    (hs : ∑ i ∈ I, H i = s) (ha : ∑ i ∈ I, a i = 1)
    (hz : ∑ i ∈ I, Z i ≤ z) : s ≤ u + z := by
  have b := sum_le_sum localPrice
  rw [hs, sum_add_distrib, ← mul_sum, ha, mul_one] at b
  exact b.trans (add_le_add le_rfl hz)

-- Average over t-subsets of u rare labels. A bin receiving positive
-- singleton mass satisfies this size bound even with freely chosen pairs
-- if the displayed row bound holds.
theorem binSize (s t u H Z : ℝ) (ht : 1 ≤ t) (hh : 0 < H)
    (pay : (u-1)*H ≤ (t-1)*Z) (row : 2*Z ≤ (s-1)*H) :
    2*(u-1) ≤ (t-1)*(s-1) := by
  apply le_of_mul_le_mul_right _ hh
  linarith only [pay, mul_le_mul_of_nonneg_left row (sub_nonneg.mpr ht)]

-- V is the variance of the affine report and W its squared coefficient norm.
theorem variance (n s V W : ℝ) (hn : 0 ≤ n)
    (lower : s*W ≤ 4*n*V) (upper : V^2 ≤ 4*s*W) :
    V ≤ 16*n := by
  by_cases hv : V ≤ 0
  · linarith
  apply le_of_mul_le_mul_right _ (lt_of_not_ge hv)
  linarith only [lower, upper]

theorem pressure (n V p j : ℝ) (hn : 1 ≤ n) (hp : 0 ≤ p) (hv : V ≤ 16*n)
    (cs : 1 ≤ (1+V)*p) (pairs : n*(n-1)*p ≤ 2*j^2) :
    n-1 ≤ 34*j^2 := by
  have h : 1 ≤ 17*n*p := cs.trans (mul_le_mul_of_nonneg_right (by linarith) hp)
  linarith only [pairs, mul_le_mul_of_nonneg_right h (sub_nonneg.mpr hn)]

-- A nonnegative low-degree weight on a product cannot hide most of its mass
-- on a small box. G is the good vertex, I indexes the other vertices.
theorem boxPrice (I : Finset ℕ) (f p : ℕ → ℝ) (G P : ℝ)
    (hp : 0 ≤ P) (hf : ∀ i ∈ I, 0 ≤ f i)
    (alt : G ≤ ∑ i ∈ I, f i) (larger : ∀ i ∈ I, P ≤ p i) :
    P*G ≤ ∑ i ∈ I, p i*f i := by
  refine (mul_le_mul_of_nonneg_left alt hp).trans ?_
  rw [mul_sum]
  exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (larger i hi) (hf i hi)

#print axioms otherPair
#print axioms totalPrice
#print axioms binSize
#print axioms variance
#print axioms pressure
#print axioms boxPrice
end Superposed
