import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PaletteTrim
open Finset
variable {A Y : Type} [DecidableEq A]

omit [DecidableEq A] in
/-- Excess above the collision-free projection cap pays for deleting a whole
overloaded output. The cap can depend on the link. -/
theorem heavy (I : Finset A) (w kept : A → ℝ) (T : ℝ)
    (rem : ∀ i ∈ I, kept i ≤ w i) (bd : ∀ i ∈ I, kept i ≤ T) :
    (∑ i ∈ I, if 2*T < w i then w i else 0) ≤
      2 * ∑ i ∈ I, (w i - kept i) := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  split
  · next h => linarith [bd i hi]
  · linarith [rem i hi]

omit [DecidableEq A] in
/-- Sum mass over links by charging each prescription for its incidences. -/
theorem links (I : Finset A) (S : Finset Y) (above : A → Y → Prop)
    [∀ i y, Decidable (above i y)] (w : Y → ℝ) (cap : ℕ)
    (pos : ∀ y ∈ S, 0 ≤ w y)
    (mult : ∀ y ∈ S, (I.filter (fun i => above i y)).card ≤ cap) :
    (∑ i ∈ I, ∑ y ∈ S, if above i y then w y else 0) ≤
      cap * (∑ y ∈ S, w y) := by
  rw [sum_comm, mul_sum]
  refine sum_le_sum fun y hy => ?_
  rw [← sum_filter, sum_const, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (mult y hy)) (pos y hy)

omit [DecidableEq A] in
/-- Turn the mean remaining mass and a pointwise cap into a count of usable
strings. The caller scales the mass by four times the alphabet size. -/
theorem usable (I : Finset A) (w : A → ℝ) (B : ℝ)
    (avg : 2 * (I.card:ℝ) ≤ ∑ i ∈ I, w i) (bd : ∀ i ∈ I, w i ≤ B) :
    (I.card:ℝ) ≤ (I.filter (fun i => 1 ≤ w i)).card * B := by
  have hs : ∑ i ∈ I, w i ≤ ∑ i ∈ I, (1 + if 1 ≤ w i then B else 0) := by
    refine sum_le_sum fun i hi => ?_
    split
    · linarith [bd i hi]
    · next h => linarith
  rw [sum_add_distrib, ← sum_filter, sum_const, sum_const, nsmul_eq_mul,
    nsmul_eq_mul, mul_one] at hs
  linarith

end PaletteTrim

#print axioms PaletteTrim.heavy
#print axioms PaletteTrim.links
#print axioms PaletteTrim.usable
