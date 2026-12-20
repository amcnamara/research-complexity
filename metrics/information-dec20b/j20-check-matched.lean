import Mathlib.Topology.MetricSpace.Contracting
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace MatchedCheck
open Metric
open scoped NNReal

/-- A certificate for a preconditioned equation on a closed metric ball.
The derivative-to-Lipschitz step and the invertible preconditioner
give respectively hLip and hroot for the actual rational map. -/
theorem root {X : Type*} [MetricSpace X] [CompleteSpace X]
    (c : X) (r : ℝ) (hr : 0 < r) (T : X → X) (sol : X → Prop)
    (hLip : ∀ x ∈ closedBall c r, ∀ y ∈ closedBall c r,
      dist (T x) (T y) ≤ (1/10:ℝ) * dist x y)
    (hstep : dist (T c) c ≤ r / 10)
    (hroot : ∀ x ∈ closedBall c r, T x = x → sol x) :
    ∃ x ∈ closedBall c r, sol x := by
  have hc : c ∈ closedBall c r := mem_closedBall_self hr.le
  have ht : Set.MapsTo T (closedBall c r) (closedBall c r) := by
    intro x hx
    rw [mem_closedBall]
    have hxc := mem_closedBall.mp hx
    linarith [dist_triangle (T x) (T c) c, hLip x hx c hc]
  have hcontract : ContractingWith (1/10 : ℝ≥0) (ht.restrict T _ _) := by
    refine ⟨by rw [one_div]; exact inv_lt_one_of_one_lt₀ (by norm_num), LipschitzWith.of_dist_le_mul ?_⟩
    intro x y
    change dist (T x.val) (T y.val) ≤ ((↑(1/10 : ℝ≥0)) : ℝ) * dist x.val y.val
    simpa using hLip x x.property y y.property
  obtain ⟨x,hx,hfix,_⟩ := ContractingWith.exists_fixedPoint'
    isClosed_closedBall.isComplete ht hcontract hc (edist_ne_top _ _)
  exact ⟨x,hx,hroot x hx hfix⟩

#print axioms root
end MatchedCheck
