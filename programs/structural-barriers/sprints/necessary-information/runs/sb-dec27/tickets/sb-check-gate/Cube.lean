import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
open scoped BigOperators

/-! Directly charge the change of distribution at the endpoint containing i
and the prediction advantage at the other endpoint. The charges can be
signed. The only local premise is a bound on their sum of squares per vertex.
The estimates supplying those charges are proved separately in review.md. -/

namespace GateCheck
variable {I : Type} [DecidableEq I] [Fintype I] [Nonempty I]

def flip (x : I → Bool) (i : I) : I → Bool :=
  Function.update x i (! x i)

omit [Fintype I] [Nonempty I] in
theorem invol (i : I) : Function.Involutive (fun x => flip x i) := by
  intro x
  simp [flip, Function.update_idem, Function.update_eq_self]

omit [Nonempty I] in
theorem reverse (c : (I → Bool) → I → ℝ) :
    (𝔼 x, 𝔼 i, c (flip x i) i) = 𝔼 x, 𝔼 i, c x i := by
  rw [expect_comm, expect_comm _ _ c]
  refine expect_congr rfl fun i _ => ?_
  rw [Fintype.expect_eq_sum_div_card, Fintype.expect_eq_sum_div_card]
  exact congrArg (· / (Fintype.card (I → Bool) : ℝ))
    (Fintype.sum_bijective _ (invol i).bijective _ _ (fun _ => rfl))

/-- Average over uniform vertices and a uniform coordinate. Each edge is
sampled from both ends. The decision need not be correct on every edge. -/
theorem twoEnds (c win : (I → Bool) → I → ℝ) (floor err budget : ℝ)
    (mean : floor ≤ 𝔼 x, 𝔼 i, win x i)
    (margin : 0 ≤ floor - err)
    (step : ∀ x i, win x i ≤ err + (c x i + c (flip x i) i))
    (localBound : ∀ x, (∑ i, (c x i)^2) ≤ budget) :
    (Fintype.card I : ℝ) * (floor - err)^2 ≤ 4 * budget := by
  let t := floor - err
  have h : t ≤ 2 * (𝔼 x, 𝔼 i, c x i) := by
    have upper := mean.trans (expect_le_expect (fun x _ =>
      expect_le_expect (fun i _ => step x i)))
    simp_rw [expect_add_distrib, Fintype.expect_const, reverse c] at upper
    dsimp [t]
    linarith only [upper]
  have hp : 0 < (Fintype.card I : ℝ) := by exact_mod_cast Fintype.card_pos
  have avg : (𝔼 x, 𝔼 i, (c x i)^2) ≤ budget / (Fintype.card I : ℝ) := by
    refine (expect_le_expect (g := fun _ => budget / (Fintype.card I : ℝ))
      (fun x _ => ?_)).trans_eq (Fintype.expect_const _)
    rw [Fintype.expect_eq_sum_div_card]
    exact div_le_div_of_nonneg_right (localBound x) hp.le
  have sq : (𝔼 x, 𝔼 i, 4 * t * c x i) ≤
      𝔼 x, 𝔼 i, (4 * (c x i)^2 + t^2) := by
    refine expect_le_expect fun x _ => expect_le_expect fun i _ => ?_
    nlinarith only [sq_nonneg (2 * c x i - t)]
  simp_rw [expect_add_distrib, Fintype.expect_const, ← Finset.mul_expect] at sq
  have aux : 0 ≤ t := margin
  have b : t^2 ≤ 4 * (budget / (Fintype.card I : ℝ)) := by
    have lower : 2 * t^2 ≤ 4 * t * (𝔼 x, 𝔼 i, c x i) := by
      linarith only [mul_le_mul_of_nonneg_left h aux]
    have mid := lower.trans sq
    have b' := mid.trans (add_le_add_right (mul_le_mul_of_nonneg_left avg
      (by norm_num : (0:ℝ) ≤ 4)) (t^2))
    linarith only [b']
  rw [← mul_div_assoc, le_div_iff₀ hp, mul_comm] at b
  exact b

#print axioms twoEnds
end GateCheck
