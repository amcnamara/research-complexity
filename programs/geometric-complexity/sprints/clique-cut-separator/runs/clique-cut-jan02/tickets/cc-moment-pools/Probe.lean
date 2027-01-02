import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PoolProbe
open Finset

-- S contains the other anchors. There is no error on the chosen diagonal.
theorem prediction (S : Finset ℕ) (a err : ℕ → ℝ) (eps : ℝ)
    (ha : ∀ i ∈ S, |a i| ≤ 1) (he : ∀ i ∈ S, |err i| ≤ eps) :
    |∑ i ∈ S, a i * err i| ≤ (S.card : ℝ)*eps := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have f : ∀ i ∈ S, |a i * err i| ≤ eps := by
    intro i hi
    rw [abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) (ha i hi)).trans (he i hi)
  simpa only [sum_const, nsmul_eq_mul] using sum_le_sum f

-- Accepted prediction b for a proposed label, true pair a, measured pair y,
-- and true bilinear evaluation c for the proposal.
theorem probe (a b c y d eps : ℝ)
    (hx : |a-y| ≤ eps) (hy : |b-y| ≤ d*eps)
    (he : |c-b| ≤ (d-1)*eps) : |a-c| ≤ 2*d*eps := by
  rw [abs_le] at hx hy he ⊢
  constructor <;> linarith

-- The anchor coefficients for each of two codes have absolute value at most one.
-- delta i is their true pair contrast against anchor i.
theorem separation (I : Finset ℕ) (a b delta : ℕ → ℝ) (eps : ℝ)
    (ha : ∀ i ∈ I, |a i| ≤ 1) (hb : ∀ i ∈ I, |b i| ≤ 1)
    (he : ∀ i ∈ I, |delta i| ≤ 2 * (I.card : ℝ) * eps) :
    |∑ i ∈ I, (a i-b i)*delta i| ≤ 4*(I.card : ℝ)^2*eps := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have h : ∀ i ∈ I, |(a i-b i)*delta i| ≤ 2*(2*(I.card : ℝ)*eps) := by
    intro i hi
    have h1 : |a i-b i| ≤ 2 := by
      linarith [abs_sub (a i) (b i), ha i hi, hb i hi]
    rw [abs_mul]
    exact mul_le_mul h1 (he i hi) (abs_nonneg _) (by norm_num)
  have h2 := sum_le_sum h
  rw [sum_const, nsmul_eq_mul] at h2
  linarith only [h2]

-- Evaluation of a spanning list of Boolean tests forces all its combinations.
theorem binary (I : Finset ℕ) (a y : ℕ → ℝ) (x : ℝ)
    (h : ∀ i ∈ I, y i = 0 ∨ y i = 1)
    (e : x*(x-1) = ∑ i ∈ I, a i * (y i*(y i-1))) : x = 0 ∨ x = 1 := by
  have hz : x*(x-1) = 0 := e.trans (sum_eq_zero fun i hi => by
    rcases h i hi with eq | eq <;> rw [eq] <;> ring)
  exact (mul_eq_zero.mp hz).imp_right sub_eq_zero.mp

-- Weight u changes a fixed label, v exchanges the two random roles.
theorem fixedGap (q u v ab : ℝ)
    (big : 4*ab ≤ u) (small : v ≤ 1) (hab : 0 ≤ ab)
    (cost : 3*u/4 - 2*ab*v ≤ q) : ab ≤ q := by
  linarith only [cost, big, mul_le_mul_of_nonneg_left small hab]

-- All four status columns can be charged against this edge's portion
-- of the uniform component, with no clipping at zero.
theorem stratum (base bias coeff : ℝ) (h : |bias| ≤ base)
    (hc : |coeff| ≤ 1) : 0 ≤ base + coeff*bias := by
  have hb : |coeff*bias| ≤ base := by
    rw [abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) hc).trans h
  linarith [(abs_le.mp hb).1]

#print axioms prediction
#print axioms probe
#print axioms separation
#print axioms binary
#print axioms fixedGap
#print axioms stratum
end PoolProbe
