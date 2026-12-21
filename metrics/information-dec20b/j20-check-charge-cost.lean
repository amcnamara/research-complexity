import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace ChargeCostReview

/-- Sum-envelope constant for the polynomial in sine squared. -/
theorem envelope (d e : ℝ) (hd : 1/201 ≤ d)
    (he : d*e ≤ 2/1024 + 3/64^2) : e ≤ 1 := by
  by_contra! h
  nlinarith

/-- Feasibility of survival fitting and two triangle bounds suffice. -/
theorem toler (bias fluct clipped fit : ℝ) (hb : bias ≤ 21/10)
    (hf : fluct ≤ 1) (hc : clipped ≤ 7/1000)
    (hfit : fit ≤ 2*(bias+fluct)) :
    clipped + fit/200 < 5/100 := by
  linarith

/-- A corrected test gap cannot fit two intervals of radius .05. -/
theorem separate (x y t s : ℝ) (h : 37/100 ≤ x-y) (ht : t ≤ 7/100)
    (hs : s ≤ 1/10) :
    2*(5/100) < x-y-t-s := by
  linarith

#print axioms envelope
#print axioms toler
#print axioms separate
end ChargeCostReview
