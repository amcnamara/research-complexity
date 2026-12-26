import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Evaluate at zero the polynomial for the lattice points above one
representative of height h in a half-open simplex cone. -/

namespace Lattice
open Finset

noncomputable def constantTerm (d h : ℕ) : ℝ :=
  ∏ j ∈ range d, (((j:ℝ)+1-h)/(j+1))

theorem zeroHeight (d : ℕ) : constantTerm d 0 = 1 := by
  unfold constantTerm
  apply prod_eq_one
  intro j _
  rw [Nat.cast_zero, sub_zero, div_self (by positivity)]

theorem middle (d h : ℕ) (lo : 0 < h) (hi : h ≤ d) : constantTerm d h = 0 := by
  unfold constantTerm
  refine prod_eq_zero (mem_range.mpr (show h-1 < d by omega)) ?_
  rw [Nat.cast_sub lo, Nat.cast_one]
  ring

theorem fullHeight (d : ℕ) : constantTerm d (d+1) = (-1)^d := by
  have hn : (∏ j ∈ range d, ((j:ℝ)+1-(d+1:ℕ))) =
      (-1:ℝ)^d * ∏ j ∈ range d, ((j:ℝ)+1) := by
    calc
      _ = ∏ j ∈ range d, ((-1:ℝ)*(((d-1-j:ℕ):ℝ)+1)) := by
        refine prod_congr rfl fun j hj => ?_
        have hjd := mem_range.mp hj
        rw [Nat.cast_sub (show j ≤ d-1 by omega), Nat.cast_sub (by omega : 1 ≤ d),
          Nat.cast_add, Nat.cast_one]
        ring
      _ = _ := by
        rw [prod_mul_distrib, prod_range_reflect (fun j => (j:ℝ)+1) d, prod_const, card_range]
  have nz : (∏ j ∈ range d, ((j:ℝ)+1)) ≠ 0 := by
    exact prod_ne_zero_iff.mpr fun j _ => by positivity
  unfold constantTerm
  rw [prod_div_distrib, hn, mul_div_cancel_right₀ _ nz]

theorem constantByHeight (d h : ℕ) (bound : h ≤ d+1) :
    constantTerm d h = if h = 0 then 1 else if h = d+1 then (-1)^d else 0 := by
  by_cases z : h = 0
  · rw [if_pos z, z, zeroHeight]
  rw [if_neg z]
  by_cases f : h = d+1
  · rw [if_pos f, f, fullHeight]
  rw [if_neg f]
  exact middle d h (by omega) (by omega)

#print axioms zeroHeight
#print axioms middle
#print axioms fullHeight
#print axioms constantByHeight

end Lattice
