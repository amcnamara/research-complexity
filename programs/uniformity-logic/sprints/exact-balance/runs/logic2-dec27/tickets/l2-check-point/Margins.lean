import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Algebra.Order.Ring.Abs

/- Finite CHECK of adverse errors. No hypotheses about unforced bits, bounds
   on individual errors, cancellation, or agreement across horizons. -/
namespace CheckPoint
open Finset

-- D is the population denominator and y is q times the numerator.
-- A is the set of thresholds declaring one after any voting.
theorem arbitraryGap (D y q w : ℤ) (A : Set ℤ)
    (hd : 0 < D) (hy : 0 ≤ y) (hq : y ≤ q * D)
    (hw : 0 ≤ w) (top : w = 0 ∨ w ∈ A)
    (maximal : ∀ i ∈ A, i ≤ w)
    (low : ∀ i ∈ A, (i - 1) * D < y)
    (high : ∀ i : ℤ, 1 ≤ i → i < q → (i + 1) * D ≤ y → i ∈ A) :
    |w * D - y| ≤ 2 * D := by
  have right : w * D - y ≤ D := by
    rcases top with e | mem
    · rw [e, zero_mul]
      omega
    · have hh := low w mem
      rw [sub_mul, one_mul] at hh
      omega
  have left : y ≤ w * D + 2 * D := by
    by_cases small : w + 1 < q
    · by_contra! h
      have mem := high (w+1) (by omega) small (by
        rw [add_mul, add_mul, one_mul]
        omega)
      have := maximal (w+1) mem
      omega
    · have := mul_le_mul_of_nonneg_right (show q ≤ w + 1 by omega) hd.le
      rw [add_mul, one_mul] at this
      omega
  exact abs_le.mpr ⟨by omega, by omega⟩

-- The signed coefficient of a prefix position is -1, 0 or 1.
-- The finite set of positions and the coefficients may differ for each label.
theorem charges {ι : Type*} (s : Finset ι) (c err : ι → ℤ)
    (unit : ∀ i ∈ s, |c i| ≤ 1) :
    |∑ i ∈ s, c i * err i| ≤ ∑ i ∈ s, |err i| := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i hi
  rw [abs_mul]
  simpa only [one_mul] using
    mul_le_mul_of_nonneg_right (unit i hi) (abs_nonneg (err i))

theorem spike {ι : Type*} [DecidableEq ι] (s : Finset ι) (c : ι → ℤ)
    (i : ι) (hi : i ∈ s) (hc : |c i| = 1) (a : ℤ) :
    |∑ j ∈ s, c j * (if j = i then a else 0)| = |a| := by
  rw [sum_eq_single_of_mem i hi (fun j _ h => by simp [h]), if_pos rfl,
      abs_mul, hc, one_mul]

-- w = log2 of window width, v = extra physical clock bits.
-- Ignore only the fixed 2^(h0/p) from the squared normalization.
-- Request u bits of accuracy even when building for a smaller budget U.
theorem squaredMargin (h h0 w K r m u U v f ell : ℤ)
    (width : h - w = h0 + 2*K + 3) (band : ell = 2*K + 2*(r+1) + f + 2)
    (pad : 8*K < 9*U + 8) (cost : f = m + U + v)
    (slack : 8*v ≤ u) (scale : U ≤ u) :
    8 * (2*(h - w - r) + ell + 2*u - m - 10*u) + u ≤ 16*h0 + 128 := by
  omega

-- Two points in the interval of radius 2^(-t-1) about the same
-- estimate differ by at most 2^(-t), after clearing dyadic denominators.
theorem interval (x y center radius : ℤ) (a : |x-center| ≤ radius)
    (b : |y-center| ≤ radius) : |x-y| ≤ 2*radius := by
  rw [abs_le] at a b ⊢
  constructor <;> omega

#print axioms arbitraryGap
#print axioms charges
#print axioms spike
#print axioms squaredMargin
#print axioms interval
end CheckPoint
