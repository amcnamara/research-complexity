import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MeasuredCuts
open Finset
variable {ι : Type} [Fintype ι]

/-- Terms are joint branches of an X-step in one external conditioning.
Below and tie compare the source to the retained anchor. The target's
time times its weak-prefix indicator is (time + 1) * below, even at wrap. -/
theorem strictMass (w time below tie : ι → ℝ) (anchor : ℝ)
    (transport : ∑ i, w i * (time i + 1) * below i =
                 ∑ i, w i * time i * (below i + tie i))
    (pinned : ∀ i, time i * tie i = anchor * tie i)
    (unit : ∑ i, w i * tie i = 1) :
    ∑ i, w i * below i = anchor := by
  have hs : ∀ i, w i * time i * (below i + tie i) =
      w i * time i * below i + anchor * (w i * tie i) := by
    intro i
    rw [mul_add, mul_assoc (w i) (time i) (tie i), pinned i]
    ring
  have ht : ∀ i, w i * (time i + 1) * below i =
      w i * time i * below i + w i * below i := by intro i; ring
  simp only [ht, hs, sum_add_distrib, ← mul_sum, unit, mul_one] at transport
  exact add_left_cancel transport

/-- Comparing anchors in the same refinement costs at least one unit
of strict-prefix mass. The lower anchor alone supplies the unit. -/
theorem separated (w low high tie : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (nested : ∀ i, low i + tie i ≤ high i)
    (unit : ∑ i, w i * tie i = 1) :
    (∑ i, w i * low i) + 1 ≤ ∑ i, w i * high i := by
  calc
    _ = ∑ i, w i * (low i + tie i) := by rw [← unit, ← sum_add_distrib]; simp [mul_add]
    _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (nested i) (hw i)

/-- One scalar weighted change, with the least significant digit first.
Each signal, except the first and last, cancels on that very transition. -/
theorem clipped (b : ℝ) (hb : 0 ≤ b) (signal change : ℕ → ℝ)
    (d : ℕ) (step : ∀ i < d, change i + b * signal (i+1) ≤ signal i) :
    (∑ i ∈ range d, b ^ i * change i) + b ^ d * signal d ≤ signal 0 := by
  induction d with
  | zero => simp
  | succ d ih =>
    have prev := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    have last := mul_le_mul_of_nonneg_left (step d (Nat.lt_succ_self _)) (pow_nonneg hb d)
    rw [sum_range_succ, pow_succ]
    linarith only [prev, last]

theorem tooLate (j d : ℕ) (hd : 2 ≤ d) :
    2*j+3 + (j+2)^d < (j+3)^d := by
  induction d, hd using Nat.le_induction with
  | base =>
    have he : (j+3)^2 = 2*j+5 + (j+2)^2 := by ring
    omega
  | succ d _ ih =>
    have h := Nat.mul_lt_mul_of_pos_right ih (show 0 < j+3 by omega)
    rw [pow_succ, pow_succ]
    have h1 : 2*j+3 ≤ (2*j+3)*(j+3) := Nat.le_mul_of_pos_right _ (by omega)
    have h2 := Nat.mul_le_mul_left ((j+2)^d) (show j+2 ≤ j+3 by omega)
    rw [Nat.add_mul] at h
    omega
end MeasuredCuts

#print axioms MeasuredCuts.strictMass
#print axioms MeasuredCuts.separated
#print axioms MeasuredCuts.clipped
#print axioms MeasuredCuts.tooLate
