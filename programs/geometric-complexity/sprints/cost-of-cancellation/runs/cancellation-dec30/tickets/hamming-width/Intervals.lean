import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The local interval charge. A regular right endpoint is treated by
transposing the product and reversing the path. -/

namespace HammingIntervals

open Finset

/-- Triangle inequalities along successive prefixes bound the endpoint
by the total edge payments. -/
theorem pathPrefix (h p : ℕ → ℝ) (n : ℕ) (start : h 0 = 0)
    (step : ∀ i < n, h (i+1) ≤ h i + p i) :
    h n ≤ ∑ i ∈ range n, p i := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [sum_range_succ]
    have a := ih (fun i h => step i (by omega))
    have b := step n (by omega)
    linarith

variable {I : Type} [Fintype I]

/-- Applied to the products after choosing a regular end per slot. -/
theorem exactEach (p h : I → ℝ) (step : ∀ i, h i ≤ p i)
    (totals : ∑ i, p i = ∑ i, h i) (i : I) : h i = p i := by
  by_contra hn
  have hlt : ∑ i, h i < ∑ i, p i :=
    sum_lt_sum (fun j _ => step j) ⟨i, mem_univ _, lt_of_le_of_ne (step i) hn⟩
  linarith

/-- After a positive edge with head z, its row factor vanishes.
The endpoint triangle and telescoped prefix therefore bound the whole
payment by that prefix. -/
theorem stop (before after total hz fz gz a b : ℝ)
    (exactPath : total = before + after) (bound : hz ≤ before)
    (via : total ≤ hz + fz*b) (diagonal : fz*gz = 0)
    (edge : 0 < a*gz) (remaining : 0 ≤ after) : after = 0 := by
  have hn : gz ≠ 0 := by
    intro e
    simp [e] at edge
  have z := (mul_eq_zero.mp diagonal).resolve_right hn
  rw [z, zero_mul] at via
  linarith

/-- The two endpoint orientations cannot both receive payment. -/
theorem orientations (fa ga fb gb : ℝ) (diagonal : fa*ga = 0)
    (edge : 0 < fa*gb) : fb*ga = 0 := by
  have h : fa ≠ 0 := by
    intro e
    simp [e] at edge
  rw [(mul_eq_zero.mp diagonal).resolve_left h, mul_zero]

/-- Each directed edge needs q slots and no position is used twice. -/
theorem budget {E : Type} [Fintype E] (paid : E → I → ℕ) (q : ℕ)
    (need : ∀ e, q ≤ ∑ i, paid e i) (cap : ∀ i, ∑ e, paid e i ≤ 1) :
    Fintype.card E * q ≤ Fintype.card I := by
  calc
    _ = ∑ _e : E, q := by simp
    _ ≤ ∑ e, ∑ i, paid e i := sum_le_sum fun e _ => need e
    _ = ∑ i, ∑ e, paid e i := sum_comm
    _ ≤ ∑ _i : I, 1 := sum_le_sum fun i _ => cap i
    _ = _ := by simp

#print axioms pathPrefix
#print axioms exactEach
#print axioms stop
#print axioms orientations
#print axioms budget

end HammingIntervals
