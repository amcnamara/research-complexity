import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Quadratic readings and comparison of separate selector observations. -/
namespace SeparateCounts
open Finset

theorem rigidPair (c a b p : ℝ)
    (x : c+a=0) (y : c+b=0) (xy : c+a+b+p=0) :
    a = -c ∧ b = -c ∧ p = c := by
  constructor
  · linarith
  constructor <;> linarith

theorem strictCount (i j : ℝ) (hi : 0 ≤ i) (h : i < j) :
    i * (i+1)/2 < j * (j+1)/2 := by
  nlinarith

theorem twoReadings (d x y : ℤ) :
    ((d+x)-d) + 2*((d+y)-d) = x + 2*y := by ring

/-- Count one selector's incidences weighted by how many required
    tests its chosen map could serve. Source and target need agree
    only on the edges used by that selector. -/
theorem compareWeight {S T : Type*} [Fintype S] [Fintype T]
    (e : S → T → ℝ) (w : S → ℝ) (v : T → ℝ)
    (lo hi : ℝ)
    (hw : ∀ s, 0 ≤ w s) (hv : ∀ t, 0 ≤ v t)
    (outbound : ∀ s, lo ≤ ∑ t, e s t)
    (inbound : ∀ t, ∑ s, e s t ≤ hi)
    (same : ∀ s t, e s t = 0 ∨ w s = v t) :
    lo * (∑ s, w s) ≤ hi * (∑ t, v t) := by
  calc
    _ ≤ ∑ s, (∑ t, e s t) * w s := by
      rw [mul_sum]
      exact sum_le_sum fun s _ => mul_le_mul_of_nonneg_right (outbound s) (hw s)
    _ = ∑ t, (∑ s, e s t) * v t := by
      simp_rw [sum_mul]
      rw [sum_comm]
      refine sum_congr rfl fun t _ => sum_congr rfl fun s _ => ?_
      rcases same s t with h|h <;> simp [h]
    _ ≤ _ := by
      rw [mul_sum]
      exact sum_le_sum fun t _ => mul_le_mul_of_nonneg_right (inbound t) (hv t)

/-- Allow several switches at a low level to pay for a single trade
    at a higher level. -/
theorem scale (b q : ℕ) (x : ℤ) :
    (2:ℤ)^q * (2^b*x) = 2^(b+q)*x := by
  rw [pow_add]
  ring

#print axioms rigidPair
#print axioms strictCount
#print axioms twoReadings
#print axioms compareWeight
#print axioms scale
end SeparateCounts
