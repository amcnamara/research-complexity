import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MaskStability

/-- In normalized units the descriptor list has minimum squared distance
one quarter. The new list minimizes total squared prediction error. -/
theorem recover (err actual fitted dist : ℝ)
    (sep : err/4 ≤ dist)
    (tri : dist ≤ 2*actual + 2*fitted)
    (fit : fitted ≤ actual) :
    err ≤ 16*actual := by linarith

/-- Here θ=1/5, and the charge is measured in bits. -/
theorem damage (D J mse : ℝ) (h : D ≤ 16*(25*mse))
    (hp : mse ≤ 4*J) :
    11*D ≤ 17600*J := by linarith

/-- Summed over m blocks, with delta the aggregate drop in wire.
No label or matching alphabet enters. -/
theorem stable (full kept reference n delta : ℝ)
    (cross : kept ≤ reference + 17600*delta)
    (prior : 15*n/100000 < full-reference) :
    15*n/100000 - 17600*delta < full-kept := by linarith

#print axioms recover
#print axioms damage
#print axioms stable
end MaskStability
