import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FreeOrder

/-- A nonconstant visited indicator has a crossing inside its original
    interval, even when the visiting order is completely scrambled. -/
theorem crossing (seen : ℕ → Bool) (i j : ℕ) (h : i ≤ j) (mix : seen i ≠ seen j) :
    ∃ t, i ≤ t ∧ t < j ∧ seen t ≠ seen (t+1) := by
  induction j with
  | zero =>
    have hi : i = 0 := by omega
    exact (mix (congrArg seen hi)).elim
  | succ j ih =>
    have h' : i ≤ j := by
      by_contra hn
      have he : i = j+1 := by omega
      exact mix (congrArg seen he)
    by_cases he : seen i = seen j
    · exact ⟨j, h', Nat.lt_succ_self _, fun eq => mix (he.trans eq)⟩
    · obtain ⟨t, hi, hj, hm⟩ := ih h' he
      exact ⟨t, hi, Nat.lt_succ_of_lt hj, hm⟩

/-- Negative correlation of selections without replacement,
    with denominators cleared. -/
theorem twoSlots (r m : ℝ) (r0 : 0 ≤ r) (m0 : 0 ≤ m) (h : r ≤ m) :
    r*(r-1)*m^2 ≤ r^2*m*(m-1) := by
  nlinarith only [mul_nonneg (mul_nonneg r0 m0) (sub_nonneg.mpr h)]

/-- The quota available after losing fewer than q slots at each earlier scan. -/
theorem quota (h j q : ℕ) (hj : j < h) :
    q + j*(q-1) ≤ h*q := by
  calc
    _ ≤ q + j*q := Nat.add_le_add_left (Nat.mul_le_mul_left j (Nat.sub_le q 1)) q
    _ = (j+1)*q := by ring
    _ ≤ _ := Nat.mul_le_mul_right q hj

/-- Discount from one fair copied pair across a cut. -/
theorem checkDiscount (p : ℝ) (hp : 1/3 ≤ p) :
    (1-p) + p/2 ≤ 5/6 := by linarith

#print axioms crossing
#print axioms twoSlots
#print axioms quota
#print axioms checkDiscount
end FreeOrder
