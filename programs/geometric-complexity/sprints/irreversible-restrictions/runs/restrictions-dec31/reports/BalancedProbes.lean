import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BalancedProbes

-- Coefficient of the old maximum and the positive linear coefficient.
def action (h g t pos : ℝ) : ℝ := (1-t)*h + pos*g

theorem keep (h g a b scale : ℝ) :
    action h g ((a-a)*scale) ((b-b)*scale) = h := by
  unfold action
  ring

theorem linearize (h g pos : ℝ) : action h g 1 pos = pos*g := by
  unfold action
  ring

-- The common label pool and two encodings cannot exhaust all tuples.
theorem exponents (budget dim small logcost : ℝ) (hb : 0 < budget)
    (hd : dim ≤ 3*budget/16) (hs : small ≤ budget/16)
    (hl : logcost ≤ budget/8) : logcost + small + dim < budget := by
  linarith

-- At least half the labels are in frequencies at most 2*load/d.
theorem frequent (d load lo hi cap : ℝ)
    (hd : 0 < d) (hsum : lo + hi = d)
    (high : 2*load*hi ≤ load*d) (low : d*lo ≤ 2*load*cap)
    (positive : 0 < load) : d*d ≤ 4*load*cap := by
  have high' : 2*hi ≤ d := by
    by_contra! h
    nlinarith [mul_pos positive (show 0 < 2*hi-d by linarith)]
  have half : d ≤ 2*lo := by linarith
  nlinarith [mul_le_mul_of_nonneg_left half hd.le]

-- Two separate discrepancies, at the input and after the nonlinearity.
theorem restore (raw actual desired old correction : ℝ)
    (hin : raw + correction = actual)
    (gate : ℝ → ℝ) (hout : old = desired - gate actual) :
    gate (raw+correction) + old = desired := by
  rw [hin, hout]
  ring

theorem record (M child Q repair ratio : ℝ)
    (bound : child ≤ M-Q+repair) (strict : M*ratio < child) :
    Q - M*(1-ratio) < repair := by linarith

#print axioms keep
#print axioms linearize
#print axioms exponents
#print axioms frequent
#print axioms restore
#print axioms record
end BalancedProbes
