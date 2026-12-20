import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GrowthRank
open Finset

/-- Pure fourth coefficient on an axis. -/
theorem fourth (a b c : ℝ) :
    let f := fun x : ℝ => (a+b*x+c*x^2)^2
    f (-2) - 4*f (-1) + 6*f 0 - 4*f 1 + f 2 = 24*c^2 := by
  dsimp
  ring

/-- Twice taking the centered second difference extracts the mixed
coefficient, including the cross term between the two pure coefficients. -/
theorem mixed (a b c d e g : ℝ) :
    let f := fun x y : ℝ => (a+b*x+c*y+d*x^2+e*x*y+g*y^2)^2
    let s := fun y : ℝ => f (-1) y - 2*f 0 y + f 1 y
    s (-1) - 2*s 0 + s 1 = 4*(e^2+2*d*g) := by
  dsimp
  ring

private theorem four (a b c d : ℝ) :
    a^2 ≤ 4*((a+b+c+d)^2+b^2+c^2+d^2) := by
  nlinarith only [sq_nonneg (a+2*b+c+d), sq_nonneg (a+b+2*c+d),
    sq_nonneg (a+b+c+2*d), sq_nonneg (b-c), sq_nonneg (b-d), sq_nonneg (c-d)]

/-- Robust sign contradiction with coefficient bounds as hypotheses. -/
theorem robust {ι : Type} [Fintype ι] (a b c d : ι → ℝ) (δ : ℝ)
    (large : 1-6*δ ≤ ∑ i, (a i)^2)
    (hb : ∑ i, (b i)^2 ≤ 6*δ) (hc : ∑ i, (c i)^2 ≤ 6*δ)
    (hd : ∑ i, (d i)^2 ≤ 6*δ)
    (signs : ∑ i, (a i + b i + c i + d i)^2 ≤ δ) :
    1 ≤ 82*δ := by
  have h := Finset.sum_le_sum (s := (univ : Finset ι))
    (fun i _ => four (a i) (b i) (c i) (d i))
  simp only [← Finset.mul_sum, Finset.sum_add_distrib] at h
  linarith only [h, large, hb, hc, hd, signs]

#print axioms fourth
#print axioms mixed
#print axioms robust
end GrowthRank
