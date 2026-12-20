import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SlackLists

/-- A large Hall deficit at one level forces gain or a visible
    profile increment on the second type for every second prior. -/
theorem forced (target coarse diag first second inc e t : ℝ)
    (bad : e+6*t ≤ target-coarse)
    (old : target-diag ≤ e+3*t+first+second)
    (rep : first ≤ t)
    (tracked : diag-coarse ≤ t+inc) :
    t ≤ second+inc := by linarith

/-- The potential combines projection energy with four times list
    growth. It increases by at least the refinement energy. -/
theorem potential (old mid next a b gain inc : ℝ)
    (refine : mid = old+inc)
    (loss : mid-next ≤ 4*gain)
    (growth : b-a = gain) :
    inc ≤ (next+4*b)-(old+4*a) := by linarith

/-- A sequence of local gain charges bounds the total number of
    bad levels for a fixed pair. -/
theorem count {ι : Type} [Fintype ι]
    (bad x y : ι → ℝ) (t cap : ℝ)
    (charge : ∀ i, t * bad i ≤ x i + y i)
    (hx : ∑ i, x i ≤ cap) (hy : ∑ i, y i ≤ cap) :
    t * (∑ i, bad i) ≤ 2*cap := by
  rw [Finset.mul_sum]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => charge i)
  rw [Finset.sum_add_distrib] at h
  linarith

#print axioms forced
#print axioms potential
#print axioms count
end SlackLists
