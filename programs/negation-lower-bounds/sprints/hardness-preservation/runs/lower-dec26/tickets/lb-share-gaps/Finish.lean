import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PinFinish

/-- Each weighted graph moment is divisible by the edge count. -/
theorem binomial (n i : ℕ) :
    ((n+1 : ℕ) : ℤ) ∣ (↑(i+1 : ℕ) : ℤ) * ↑((n+1).choose (i+1)) := by
  refine ⟨(n.choose i : ℤ), ?_⟩
  rw [mul_comm]
  exact_mod_cast (Nat.succ_mul_choose_eq n i).symm

/-- u and v are the actual weighted count changes. The two interval
premises say each was rounded up by at most one denomination. -/
theorem overshoot (q s a b d m u v : ℤ)
    (size : 0 < q) (start : 0 ≤ s) (stop : s+1 ≤ q)
    (left : 0 ≤ u-((s+1)*d-m) ∧ u-((s+1)*d-m) ≤ a)
    (right : 0 ≤ v-(m-s*d) ∧ v-(m-s*d) ≤ b)
    (du : q ∣ s*u) (dv : q ∣ (s+1)*v) (dm : q ∣ m) :
    ∃ t : ℤ, 0 ≤ t ∧ t ≤ a+b ∧ s*u + (s+1)*v - q*t = m := by
  obtain ⟨t, eq⟩ := Int.dvd_sub (Int.dvd_add du dv) dm
  have id : q*t = s*(u-((s+1)*d-m)) + (s+1)*(v-(m-s*d)) := by
    rw [← eq]
    ring
  have hs : 0 ≤ s+1 := by omega
  refine ⟨t, nonneg_of_mul_nonneg_right ?_ size, le_of_mul_le_mul_left ?_ size, ?_⟩
  · rw [id]
    exact add_nonneg (mul_nonneg start left.1) (mul_nonneg hs right.1)
  · rw [id, mul_add]
    exact add_le_add (mul_le_mul (by omega : s ≤ q) left.2 left.1 size.le)
      (mul_le_mul stop right.2 right.1 size.le)
  · omega

/-- After deleting t words at column one, the last incidence vector
sums to j times the remaining count, regardless of which words were used. -/
theorem last_sum (j q s d m u v t y : ℤ)
    (hy : y = j*d-m) (hm : s*u + (s+1)*v - q*t = m) :
    y-(j-s)*u-(j-s-1)*v+q*(j-1)*t = j*(d-u-v+q*t) := by
  rw [hy, ← hm]
  ring

/-- A change of cutoff from one to two changes just the count-one column. -/
theorem first_step (s : ℕ) :
    (if 1 ≤ s then (1 : ℤ) else 0) - (if 2 ≤ s then 1 else 0)
      = (if s = 1 then 1 else 0) := by
  split_ifs <;> omega

#print axioms binomial
#print axioms overshoot
#print axioms last_sum
#print axioms first_step
end PinFinish
