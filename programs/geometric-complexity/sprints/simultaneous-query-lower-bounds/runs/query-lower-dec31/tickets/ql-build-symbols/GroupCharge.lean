import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset Real

namespace GroupCharge

variable {X G B T S : Type*} [Fintype X] [Fintype G] [Fintype B]
  [Fintype T] [Fintype S]

/-- Negative entropy. A zero probability contributes zero. -/
noncomputable def negEnt (p : X → ℝ) := ∑ x, p x * log (p x)

noncomputable def slope (p r : X → ℝ) := ∑ x, (r x - p x) * log (p x)

/-- The second argument is positive on the support of the first
in the application to the minimizing face. -/
noncomputable def relEnt (r p : X → ℝ) := ∑ x, r x * (log (r x) - log (p x))

theorem remainder (r p : X → ℝ) :
    relEnt r p = negEnt r - negEnt p - slope p r := by
  unfold relEnt negEnt slope
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  exact sum_congr rfl fun _ _ => by ring

/-- (3), given minimality on the support face and stationarity there.
Dropping to a smaller support cannot increase the rank penalty. -/
theorem contract (κ : ℝ) (p r : X → ℝ) (pg rg : G → B → ℝ)
    (opt : κ * negEnt p - ∑ g, negEnt (pg g) ≤
           κ * negEnt r - ∑ g, negEnt (rg g))
    (stationary : κ * slope p r = ∑ g, slope (pg g) (rg g)) :
    ∑ g, relEnt (rg g) (pg g) ≤ κ * relEnt r p := by
  simp_rw [remainder, sum_sub_distrib]
  linarith

/-- Rank lost on the zero branch rules out rare support. -/
theorem support (κ L z : ℝ)
    (hz : 0 ≤ z) (small : z ≤ 1/2)
    (cost : 1 - z ≤ 2 * κ * L * √z) :
    1 ≤ 16 * κ^2 * L^2 * z := by
  have h : 1 ≤ 4 * κ * L * √z := by linarith
  have q : 1 ≤ (4 * κ * L * √z)^2 := by nlinarith only [h]
  rw [mul_pow, sq_sqrt hz] at q
  linarith

/-- The small-rank covariance step before (6) in coordinates on
the positive eigenspace of one restricted group. -/
theorem letter (a : T → ℝ) (b : S → T → ℝ) :
    ∑ s, (∑ t, a t * b s t)^2 ≤
        (Fintype.card T : ℝ) * ∑ t, (a t)^2 * ∑ s, (b s t)^2 := by
  have entry : ∀ s, (∑ t, a t * b s t)^2 ≤
      (Fintype.card T : ℝ) * ∑ t, (a t)^2 * (b s t)^2 := by
    intro s
    have h := sum_mul_sq_le_sq_mul_sq univ (fun _ : T => (1 : ℝ))
      (fun t => a t * b s t)
    simpa only [one_mul, one_pow, sum_const, card_univ, nsmul_eq_mul, mul_one, mul_pow]
      using h
  calc
    _ ≤ ∑ s, (Fintype.card T : ℝ) * ∑ t, (a t)^2 * (b s t)^2 :=
      sum_le_sum fun s _ => entry s
    _ = _ := by
      rw [← mul_sum, sum_comm]
      simp_rw [← mul_sum]

#print axioms remainder
#print axioms contract
#print axioms support
#print axioms letter

end GroupCharge
