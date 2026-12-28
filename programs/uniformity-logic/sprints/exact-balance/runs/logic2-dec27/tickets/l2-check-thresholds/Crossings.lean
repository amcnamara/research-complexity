import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Checks on the collision bound, a common transcript, and the last
   conversion to counts of forced mistakes. All fractions are exact. -/
namespace CheckThresholds
open Finset

-- The diagonal expansion is a hypothesis. Both shifts act on the same base.
theorem covariance {I : Type} (masks : Finset I) (c bias : I → ℝ)
    (w D corr : ℝ)
    (energy : ∑ i ∈ masks, (c i)^2 = w * (1 - w))
    (small : ∀ i ∈ masks, (D * bias i)^2 ≤ 1)
    (diag : corr - w^2 = ∑ i ∈ masks, (c i)^2 * (bias i)^2) :
    D^2 * (corr - w^2) ≤ w * (1 - w) := by
  rw [diag, ← energy, mul_sum]
  refine sum_le_sum ?_
  intro i hi
  calc
    _ = (c i)^2 * (D * bias i)^2 := by ring
    _ ≤ (c i)^2 * 1 := mul_le_mul_of_nonneg_left (small i hi) (sq_nonneg _)
    _ = _ := mul_one _

-- Count ordered pairs including both orientations of a change.
theorem pairs (D p corr : ℝ) (d : 4 ≤ D) (lo : 0 ≤ p) (hi : D*p ≤ 1/4)
    (cov : D^2 * (corr - p^2) ≤ p * (1 - p)) :
    D * (D - 1) * corr ≤ D*p/2 := by
  have dp : 0 ≤ D*p := mul_nonneg (by linarith) lo
  have c : D^2*corr ≤ (D*p)^2 + p := by nlinarith [sq_nonneg p]
  have pos : 0 ≤ D*(D-1) := mul_nonneg (by linarith) (by linarith)
  rcases le_total corr 0 with neg | nonneg
  · linarith [mul_nonpos_of_nonneg_of_nonpos pos neg]
  nlinarith [mul_nonneg (show 0 ≤ D by linarith) nonneg,
    mul_nonneg (show 0 ≤ D - 4 by linarith) lo,
    mul_nonneg dp (sub_nonneg.mpr hi)]

-- k is the number of ones among eight replies. A dirty row may be free.
def cost (k : ℕ) (label dirty : Bool) : ℕ :=
  if dirty then 0 else if label then 8 - k else k

theorem octet (k : ℕ) (hk : k ≤ 8) (x y a b : Bool) :
    4 * (if decide (4 < k) = x then 0 else 1) ≤
        4 * a.toNat + cost k x a ∧
    8 * (if x = y then 0 else 1) ≤
        8 * (a.toNat + b.toNat) + cost k x a + cost k y b := by
  cases x <;> cases y <;> cases a <;> cases b <;>
    simp [cost] <;> split_ifs <;> omega

-- Common replies, possibly quite different dirty rows for each population.
-- The two costs and the distances are counts, before normalizing by N.
theorem incompatible (N q x y u v d : ℝ) (n : 0 < N) (big : 2^35 ≤ q)
    (ux : 0 ≤ x) (uy : 0 ≤ y) (cx : q*x ≤ N) (cy : q*y ≤ N)
    (bu : 2^36*u ≤ 8*N) (bv : 2^36*v ≤ 8*N)
    (charge : 8*d ≤ 8*(x+y)+u+v) (gap : N ≤ 2^32*d) : False := by
  linarith [mul_le_mul_of_nonneg_right big ux, mul_le_mul_of_nonneg_right big uy]

-- For one map, the guessed message fits every majority report within
-- the same uniform radius as the truth. Only the truth incurs query costs.
theorem majority (N q x u d : ℝ) (n : 0 < N) (big : 2^35 ≤ q)
    (ux : 0 ≤ x) (cx : q*x ≤ N) (bu : 2^36*u ≤ 8*N)
    (charge : 4*d ≤ 2*(4*x+u)) : 2^32*d < N := by
  linarith [mul_le_mul_of_nonneg_right big ux]

-- Each erroneous forced answer costs at least one sixth. The available
-- absolute error budgets apply to the full shell for each exponent.
theorem lastStep {I : Type} (exps : Finset I) (N q : ℝ) (n : 0 ≤ N)
    (hq : 0 ≤ q) (num : exps.card ≤ 3)
    (miss err : I → ℝ)
    (price : ∀ i ∈ exps, miss i ≤ 6 * err i)
    (budget : ∀ i ∈ exps, q * err i ≤ 3 * N) :
    q * (∑ i ∈ exps, miss i) ≤ 54 * N := by
  rw [mul_sum]
  calc
    _ ≤ ∑ _i ∈ exps, (18:ℝ) * N := by
      refine sum_le_sum ?_
      intro i hi
      linarith [mul_le_mul_of_nonneg_left (price i hi) hq, budget i hi]
    _ = (exps.card:ℝ) * (18 * N) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ 54 * N := by
      have hn : (exps.card:ℝ) ≤ 3 := by exact_mod_cast num
      linarith [mul_le_mul_of_nonneg_right hn n]

#print axioms covariance
#print axioms pairs
#print axioms octet
#print axioms incompatible
#print axioms majority
#print axioms lastStep
end CheckThresholds
