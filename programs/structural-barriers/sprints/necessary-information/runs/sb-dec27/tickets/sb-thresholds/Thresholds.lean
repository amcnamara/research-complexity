import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The finite adaptive test in pilot.md. At a node the predictor chooses
    any remaining index. It may use different continuations after a correct
    and an incorrect prediction. The one-step lower bounds b are fixed after
    seeing all the lists. The payoff is z raised to the number of mistakes. -/

namespace Thresholds
open Finset

variable {ι : Type} [DecidableEq ι]

/-- Generated payoffs. A branch removes its index in either continuation. -/
inductive Play (b : ι → ℝ) (z : ℝ) : Finset ι → ℝ → Prop where
  | done : Play b z ∅ 1
  | branch {s : Finset ι} {i : ι} {p x y : ℝ} (hi : i ∈ s)
      (lo : b i ≤ p) (upper : p ≤ 1)
      (good : Play b z (s.erase i) x) (bad : Play b z (s.erase i) y) :
      Play b z s ((1-p)*x + p*z*y)

/-- The conditional exponential moment inequality preceding (11). -/
theorem adaptiveBound {b : ι → ℝ} {z score : ℝ} {s : Finset ι}
    (hb : ∀ i, 0 ≤ b i) (hb' : ∀ i, b i ≤ 1)
    (hz : 0 ≤ z) (hz' : z ≤ 1) (a : Play b z s score) :
    score ≤ ∏ i ∈ s, (1 - b i + b i*z) := by
  induction a with
  | done => simp
  | @branch s i p x y hi lo upper _ _ ih₁ ih₂ =>
    let f (j : ι) := 1 - b j + b j*z
    let R := ∏ j ∈ s.erase i, f j
    have hR : 0 ≤ R := prod_nonneg (fun j _ =>
      add_nonneg (sub_nonneg.mpr (hb' j)) (mul_nonneg (hb j) hz))
    have step : 1-p+p*z ≤ f i := by
      change 1-p+p*z ≤ 1-b i+b i*z
      linarith only [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hz')]
    have left := mul_le_mul_of_nonneg_left ih₁ (sub_nonneg.mpr upper)
    have right := mul_le_mul_of_nonneg_left ih₂ (mul_nonneg (le_trans (hb i) lo) hz)
    calc
      _ ≤ (1-p)*R+p*z*R := add_le_add left right
      _ = (1-p+p*z)*R := by ring
      _ ≤ f i * R := mul_le_mul_of_nonneg_right step hR
      _ = ∏ j ∈ s, f j := mul_prod_erase _ f hi

/-- Finite version of the reversal bound. The nuisance term permits
    uniform additive errors in the high charge and the low wrong mass. -/
theorem reversal (α ρ qHigh qLow switched extra err : ℝ)
    (hα : 0 < α) (hα' : α ≤ 1)
    (cost : 2/3 * (7/3 + qHigh + α * extra) ≤ ρ + err)
    (floorHigh : 1/27 ≤ qHigh + err)
    (floorLow : 1/27 ≤ qLow + err)
    (hSwitch : switched ≤ 2 * extra + qHigh - qLow) :
    α * switched ≤ 3 * (ρ - 128/81) + 5*err := by
  have s := mul_le_mul_of_nonneg_left hSwitch hα.le
  have t := mul_le_mul_of_nonneg_left floorLow hα.le
  have u := mul_le_mul_of_nonneg_left floorHigh (show 0 ≤ 2 - α by linarith only [hα'])
  linarith only [s, t, u, cost]

/-- Converting orientation error into the leading coefficient, with slack
    to absorb finite-sample estimates. -/
theorem pilotPrice (r₀ r₁ q α U ρ m e err : ℝ)
    (balance : 1/9 ≤ 3 * (4/27) * r₀ - (3/4)*(8/27)*r₁ + err)
    (mass : (4/27)*r₀ + (8/27)*r₁ ≤ q + err)
    (cost : 2/3 * (7/3 + q + α*U) ≤ ρ + err)
    (prediction : e ≤ m + r₁ + err)
    (slack : 0 ≤ err) :
    128/81 + (20/81)*(e-m) + 2/3*α*U ≤ ρ + 3*err := by
  linarith only [balance, mass, cost, prediction, slack]

#print axioms adaptiveBound
#print axioms reversal
#print axioms pilotPrice
end Thresholds
