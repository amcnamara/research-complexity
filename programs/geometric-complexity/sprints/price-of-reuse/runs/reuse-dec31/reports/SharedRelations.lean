import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SharedRelations
open Finset

/-- Comparison of the grids with control values zero and one separates the intercept. -/
theorem twoGrids (x mass : ℝ) (zero : x = 0) (one : x - mass = 0) :
    mass = 0 := by linarith

/-- Even-parity triples affinely span. A bit flip then gives the other fiber. -/
theorem evenTriple (x y z : ℝ) (xy : x+y = 0) (xz : x+z = 0)
    (yz : y+z = 0) : x = 0 ∧ y = 0 ∧ z = 0 := by
  constructor
  · linarith
  constructor <;> linarith

/-- An exchanged column cannot carry zero weight if the dropped coefficient
was nonzero. Here beta is its coordinate along the dropped column. -/
theorem swap (old beta weight : ℝ) (used : old ≠ 0) (coord : weight * beta = old) :
    weight ≠ 0 := by
  intro h
  apply used
  rw [← coord, h, zero_mul]

/-- Testing a relation after an exchange forces the tested interpolation value. -/
theorem propagate (weight actual predicted : ℝ) (nz : weight ≠ 0)
    (same : weight * (actual-predicted) = 0) : actual = predicted := by
  exact sub_eq_zero.mp ((mul_eq_zero.mp same).resolve_left nz)

/-- A lifted word with its assigned label, for either control value. -/
theorem oriented (a u x : ℝ) (bit : a = 0 ∨ a = 1) :
    (2*a-1) * (u+a-2*u*a)*x = (a-u)*x := by
  rcases bit with h|h <;> rw [h] <;> ring

theorem polygon (s t : ℝ) : t^2 - 2*s*t - (s^2 - 2*s*s) = (t-s)^2 := by ring

/-- If one coordinate has nonzero slope, each pair contributes a nonzero value. -/
theorem paired (a b slope : ℝ) (step : b-a = slope) (nz : slope ≠ 0) :
    a ≠ 0 ∨ b ≠ 0 := by
  by_contra! h
  exact nz (by linarith [h.1, h.2])

/-- The label penalty is removed as a single physical coefficient. -/
theorem removePenalty {ι : Type} (s : Finset ι) (u z : ι → ℝ) (p : ℝ) :
    (∑ i ∈ s, u i * (z i + p)) - (∑ i ∈ s, u i) * p = ∑ i ∈ s, u i * z i := by
  simp_rw [mul_add]
  rw [sum_add_distrib, sum_mul, add_sub_cancel_right]

#print axioms twoGrids
#print axioms evenTriple
#print axioms swap
#print axioms propagate
#print axioms oriented
#print axioms polygon
#print axioms paired
#print axioms removePenalty
end SharedRelations
