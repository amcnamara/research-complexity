import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar and finite-sum steps in rank.md. The norm, spectral and
    projection estimates on actual matrices remain external premises. -/
namespace RankPrice
open Finset

/-- The two-exchange argument in (6). Here n is the squared norm of
    the projected center, a its pairing with the new mask, t the
    subtracted trace contribution and u the norm of the center. -/
theorem ballScore (n a t u : ℝ) (hu : 6 ≤ u) (hsq : n = u^2)
    (ha : n - 2*u ≤ a) (ht : t ≤ 2*n) : 1 ≤ a^2 - t := by
  have hn : 36 ≤ n := by nlinarith
  have hb : 3*u ≤ a := by nlinarith
  have hc : (3*u)^2 ≤ a^2 := by nlinarith
  nlinarith

/-- On a segment, removing the trace contribution removes precisely
    the common uniform part, in every quadratic reading. -/
theorem segment (base uniform theta residual : ℝ)
    (h : residual = base+theta*uniform) :
    residual-theta*uniform = base := by
  linarith

variable {I : Type*} [Fintype I]

theorem scoreSum (weight score : I → ℝ)
    (hw : ∀ i, 0 ≤ weight i) (hs : ∀ i, 1 ≤ score i) :
    ∑ i, weight i ≤ ∑ i, weight i * score i := by
  apply sum_le_sum
  intro i _
  exact le_mul_of_one_le_right (hw i) (hs i)

/-- A short form killing every large term cannot miss the whole
    receiving direction in the presence of positive ball mass. -/
theorem forceSpan (inside outside traceContribution reading mass score bound scale : ℝ)
    (he : mass ≤ score) (hd : 0 ≤ scale) (ht : 0 ≤ traceContribution)
    (hr : reading = inside + outside - traceContribution)
    (hc : scale * score ≤ reading)
    (hl : inside + outside ≤ bound) (hb : bound < scale * mass) : False := by
  linarith [mul_le_mul_of_nonneg_left he hd]

/-- Apply the uniform lower eigenvalue on a unit direction orthogonal
    to the receiving span to bound any feasible subtraction. -/
theorem floor (theta t nu uniform outside cap : ℝ)
    (hn : 0 < nu) (hu : nu ≤ uniform) (hc : outside ≤ cap)
    (he : 0 ≤ outside) (h : 0 ≤ (theta-t)*uniform + outside) :
    t ≤ theta + cap/nu := by
  rw [← sub_le_iff_le_add', le_div_iff₀ hn]
  by_cases hl : t ≤ theta
  · exact (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hl) hn.le).trans (he.trans hc)
  · linarith [mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr (le_of_not_ge hl))]

/-- Projector error after the dyadic scale is chosen. -/
theorem resolvent (error perturbation s gap rho : ℝ)
    (hs : 0 < s) (hg : 0 < gap)
    (he : error ≤ perturbation/s + s/gap)
    (h1 : perturbation < rho/2*s) (h2 : s < rho/2*gap) :
    error < rho := by
  linarith [(div_lt_iff₀ hs).mpr h1, (div_lt_iff₀ hg).mpr h2]

#print axioms ballScore
#print axioms segment
#print axioms scoreSum
#print axioms forceSpan
#print axioms floor
#print axioms resolvent
end RankPrice
