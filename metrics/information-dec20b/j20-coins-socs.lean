import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CompatibleSquares
open Finset

/-- The trace pairing for a real amplitude, with its cut index set explicit. -/
theorem trace_pair {I : Type*} (s : Finset I) (a b : I → ℝ) :
    ∑ i ∈ s, ∑ j ∈ s, (a i * a j) * (b j * b i) =
    (∑ i ∈ s, a i * b i)^2 := by
  rw [pow_two, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  ring

/-- The same pairing for a disjoint union of blocks with distinct cut sizes. -/
theorem trace_blocks {K I : Type*} (r : Finset K) (s : K → Finset I)
    (a b : K → I → ℝ) :
    ∑ k ∈ r, ∑ i ∈ s k, ∑ j ∈ s k, (a k i * a k j) * (b k j * b k i) =
    ∑ k ∈ r, (∑ i ∈ s k, a k i * b k i)^2 :=
  sum_congr rfl (fun k _ => trace_pair (s k) (a k) (b k))

/-- Integer positivity at every point, even at consecutive roots
of the unshifted polynomial. -/
theorem positive (t s : ℤ) : 1 ≤ 8 * ((t-s)*(t-s-1)) + 1 := by
  have h : 0 ≤ (t-s)*(t-s-1) := by
    rcases le_or_gt t s with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  omega

/-- h pairs forced to one offset the center for every pattern size m. -/
theorem shift (t h m s : ℝ) (hh : 2*h + m = 2*s+1) :
    8 * ((t+h-s)*(t+h-s-1)) + 1 = 8 * ((t-m/2)^2-1/8) := by
  have he : h = s + 1/2 - m/2 := by linarith
  rw [he]
  ring

/-- The constant and degree-two parts under the noisy pseudoexpectation.
Here z is rho squared, the centered-square expectation before noise is zero. -/
theorem noisy (m z : ℝ) (hz : 4*m*(1-z) = 1) :
    m/4 + z * (0 - m/4) - 1/8 = -1/16 := by
  linarith

end CompatibleSquares

#print axioms CompatibleSquares.trace_pair
#print axioms CompatibleSquares.trace_blocks
#print axioms CompatibleSquares.positive
#print axioms CompatibleSquares.shift
#print axioms CompatibleSquares.noisy
