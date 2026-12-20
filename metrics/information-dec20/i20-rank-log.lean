import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Star.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RankLog
open Finset

/-- The recovery contraction identity before using positivity.
A = S^z, B = S₀^(-z), P = support(S₀). The inclusion and trace
assumptions work both for partial trace and classical averaging. -/
theorem recovery {U V K : Type*} [Monoid U] [Monoid V]
    [StarMul U] [StarMul V] (j : U → V) (tr : V → K) (small : U → K)
    (A S : V) (B S₀ P H : U)
    (js : ∀ x, star (j x) = j (star x))
    (dual : ∀ x y, tr (j x * S * j y) = small (x * S₀ * y))
    (ha : star A * A = S) (hb : star B * S₀ * B = P) :
    tr (star (A * j (B*H)) * (A * j (B*H))) = small (star H * P * H) := by
  rw [star_mul, js, ← mul_assoc, mul_assoc (j _) (star A) A, ha, dual]
  rw [star_mul, ← hb]
  simp only [mul_assoc]

/-- There is a step with small total loss. The intermediate
information after observing the rotation is allowed to vary. -/
theorem step (T : ℕ) (hT : 0 < T) (I J : ℕ → ℝ) (a : ℝ)
    (start : I 0 ≤ T * a) (stop : 0 ≤ I T) :
    ∃ j < T, I j - J j + (J j - I (j+1)) ≤ a := by
  by_contra! bad
  have h : ∑ _ ∈ range T, a < ∑ i ∈ range T, (I i - I (i+1)) := by
    apply sum_lt_sum_of_nonempty (nonempty_range_iff.mpr hT.ne')
    intro i hi
    linarith [bad i (mem_range.mp hi)]
  rw [sum_range_sub', sum_const, card_range, nsmul_eq_mul] at h
  linarith

/-- Clearing denominators in the nonnegative quartic criterion. -/
theorem determinant (a b c : ℝ) :
    (2*a+c)*(2*b+a)*(2*c+b) - a*(2*b+a)*(2*c+b)
    - b*(2*a+c)*(2*c+b) - c*(2*a+c)*(2*b+a) =
    a^2*b+b^2*c+c^2*a-3*a*b*c := by ring

/-- Three diagonal coefficients with unit norms and pairwise
inner products -1 cannot sum to a vector of nonnegative squared norm. -/
theorem obstruction {ι : Type*} [Fintype ι] (a b c : ι → ℝ)
    (ha : ∑ i, (a i)^2 = 1) (hb : ∑ i, (b i)^2 = 1)
    (hc : ∑ i, (c i)^2 = 1) (ab : ∑ i, a i * b i = -1)
    (ac : ∑ i, a i * c i = -1) (bc : ∑ i, b i * c i = -1) : False := by
  have h : 0 ≤ ∑ i, ((a i)^2 + (b i)^2 + (c i)^2 +
      2*(a i*b i) + 2*(a i*c i) + 2*(b i*c i)) := by
    exact sum_nonneg fun i _ => by nlinarith [sq_nonneg (a i + b i + c i)]
  simp only [sum_add_distrib, ← mul_sum] at h
  linarith

#print axioms recovery
#print axioms step
#print axioms determinant
#print axioms obstruction
end RankLog
