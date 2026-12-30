import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinimizingCompletions

/-- The free multiplier disappears from the pairing in (11).
The scalar names are the contractions with the two variable blocks. -/
theorem dualPayment (rw bz aw cb uw vb : ℝ)
    (eqn : uw + vb = 0) (stationary : bz = cb - vb) :
    (rw + bz) - (rw - aw + uw) = aw + cb := by
  linarith

/-- The larger support need not be achieved at the column translation. -/
theorem losingColumn (large small support vz wz pS aS : ℝ)
    (loss : small = large + aS) (dual : vz - wz = pS) :
    large + support - vz + (pS + aS) = small + support - wz := by
  linarith

/-- One optimum of the dual works at every minimizing completion. -/
theorem commonWinner (primal dual vz payment : ℝ)
    (tie : primal = dual) (cost : vz ≤ primal) (nn : 0 ≤ payment)
    (pairing : vz - dual = payment) :
    vz = primal ∧ payment = 0 := by
  constructor <;> linarith

/-- Loss at a single reset selector, one edge of (22). -/
theorem resetEdge (X t l r : ℝ) :
    t*l + (X-t)*r - X*l*r = t*l*(1-r) + (X-t)*(1-l)*r := by
  ring

/-- Formula (18) excludes small changes of a support even when the
replacement agrees with the given support only at the endpoints. -/
theorem redesignGap (q₀ q₁ qm j₀ j₁ jm B : ℝ)
    (aff : 2*qm = q₀+q₁) (bend : B ≤ (j₀+j₁)/2-jm) :
    B ≤ (qm-jm) - ((q₀-j₀)+(q₁-j₁))/2 := by
  linarith

/-- Split the segment at its midpoint. On either half the endpoint
has height q and the midpoint has smaller height m. -/
theorem strictChord (q j m t : ℝ)
    (ht : 0 < t) (drop : m < q) (conv : j ≤ (1-t)*q+t*m) :
    j < q := by
  linarith [mul_pos ht (sub_pos.mpr drop)]

#print axioms dualPayment
#print axioms losingColumn
#print axioms commonWinner
#print axioms resetEdge
#print axioms redesignGap
#print axioms strictChord

end MinimizingCompletions
