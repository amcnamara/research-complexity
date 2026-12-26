import Mathlib.Probability.Distributions.Poisson
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
Single-pool identities used by the duration and menu arguments. The generating
function and restoration comparison sum over the full natural-number alphabet.
-/

namespace PoissonPools

open Real ProbabilityTheory
open scoped NNReal

/-- The scalar Poisson KL formula satisfies (2) on positive means. -/
theorem klBound (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    a * log (a / b) - a + b ≤ (a - b)^2 / b := by
  have h := mul_le_mul_of_nonneg_left
    (log_le_sub_one_of_pos (div_pos ha hb)) ha.le
  calc
    _ ≤ a * (a / b - 1) - a + b := by linarith
    _ = _ := by field_simp; ring

/-- Absolute convergence holds even at a negative argument. -/
theorem pgf (m : ℝ≥0) (z : ℝ) :
    HasSum (fun n : ℕ => poissonPMFReal m n * z^n)
      (exp ((m : ℝ) * (z-1))) := by
  have h : HasSum (fun n : ℕ => ((m : ℝ)*z)^n / (n.factorial : ℝ))
      (exp ((m : ℝ)*z)) := by
    rw [exp_eq_exp_ℝ]
    exact NormedSpace.expSeries_div_hasSum_exp ℝ _
  have g := h.mul_left (exp (-(m : ℝ)))
  rw [← exp_add, show -(m : ℝ) + m*z = (m : ℝ)*(z-1) by ring] at g
  apply g.congr_fun
  intro n
  unfold poissonPMFReal
  rw [mul_pow]
  ring

/-- Parity of a Poisson count gives the single-jump parity signal. -/
theorem parity (m : ℝ≥0) :
    HasSum (fun n : ℕ => poissonPMFReal m n * (-1 : ℝ)^n)
      (exp (-2 * (m : ℝ))) := by
  convert pgf m (-1) using 2
  ring

/-- Radon-Nikodym identity for the deletion of a positive in a single pool. -/
theorem restore (q : ℝ≥0) (s n : ℕ) :
    poissonPMFReal (q * (s + 1)) n *
      (exp q * ((s : ℝ) / (s + 1))^n) = poissonPMFReal (q * s) n := by
  unfold poissonPMFReal
  push_cast
  have e : exp (-(q * ((s : ℝ) + 1))) * exp q = exp (-(q * (s : ℝ))) := by
    rw [← exp_add]
    congr 1
    ring
  rw [← e]
  have h : (q : ℝ) * ((s : ℝ)+1) * ((s : ℝ)/(s+1)) = q * (s : ℝ) := by
    field_simp; ring
  have hn := congrArg (fun a : ℝ => a^n) h
  dsimp only at hn
  rw [mul_pow] at hn
  rw [← hn]
  ring

/-- Exact second moment against restoration, including zero occupancy. -/
theorem restoreSecond (q : ℝ≥0) (s : ℕ) :
    HasSum (fun n : ℕ => poissonPMFReal (q*(s+1)) n *
        (exp q * ((s : ℝ)/(s+1))^n)^2)
      (exp ((q : ℝ)/(s+1))) := by
  have h := (pgf (q * (s+1)) (((s : ℝ)/(s+1))^2)).mul_left
    (exp (q : ℝ) * exp q)
  have e : exp (q : ℝ) * exp q *
      exp (((q * (s + 1) : ℝ≥0) : ℝ) * (((s : ℝ)/(s+1))^2 - 1)) =
      exp ((q : ℝ)/(s+1)) := by
    rw [← exp_add, ← exp_add]
    congr 1
    push_cast
    field_simp
    ring
  rw [e] at h
  apply h.congr_fun
  intro n
  rw [← pow_mul, Nat.mul_comm, pow_mul]
  ring

/-- The true count may exceed the clipped total, without any tail cutoff. -/
theorem lost (z a : ℝ) (ha : 0 < a) : z - min z a ≤ z^2 / a := by
  rw [le_div_iff₀ ha]
  rcases le_total z a with h | h
  · rw [min_eq_left h, sub_self, zero_mul]
    exact sq_nonneg _
  · rw [min_eq_right h]
    nlinarith [sq_nonneg (z-a), mul_nonneg ha.le (sub_nonneg.mpr h)]

/-- Expand the short-duration target in normalized observations. The second
slope is paired with q₂/2 even though the first calibration ratio uses q₂/q. -/
theorem shortCoefficients (q q₂ qt y t z m a b c d : ℝ)
    (hq : q ≠ 0) (hy : y ≠ 0) (ht : t ≠ 0) (hm : m ≠ 0) :
    (z/(m*y)) * (q/(t*y)) * (a*(q₂/q-c) + b*(qt/(t*q)-d)) =
      z/(m*t*y^2) * (-(a*c+b*d)*q + 2*a*(q₂/2) + b*(qt/t)) := by
  field_simp
  ring

#print axioms shortCoefficients
#print axioms klBound
#print axioms pgf
#print axioms parity
#print axioms restore
#print axioms restoreSecond
#print axioms lost
end PoissonPools
