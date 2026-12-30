import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local implications for the grid comparison count.
The geometry producing the parity witnesses is a separate hand proof. -/

namespace GridFaces

open Finset

/-- Subtract the common reference value. At the left endpoint the
unperturbed excess is zero. The three added values obey midpoint convexity. -/
theorem midpoint {err margin excess mid a b c l r o : ℝ}
    (large : 4 * err < margin)
    (target : 2 * mid ≤ max 0 (excess - margin))
    (addition : 2 * c ≤ a + b)
    (left : a - err ≤ l) (right : excess + b - err ≤ r)
    (middle : o ≤ mid + c + err)
    (branch : 2 * o = l + r) :
    excess ≤ 4 * err := by
  rcases le_total 0 (excess - margin) with h | h
  · rw [max_eq_right h] at target
    linarith
  · rw [max_eq_left h] at target
    linarith

/-- Transfer a prefix slack estimate from the lattice witness to the real point. -/
theorem slack {err M a b e : ℝ}
    (small : 4 * err ≤ M) (bound : e ≤ 4 * err)
    (pay : -b ≤ e) (move : b - a ≤ M) :
    -2 * M ≤ a := by
  linarith

/-- At a minimizer of the sum of the slacks, no individual slack is large. -/
theorem individual {ι : Type*} (I : Finset ι) (s : ι → ℝ)
    {M : ℝ} (nn : 0 ≤ M) (low : ∀ i ∈ I, -2 * M ≤ s i)
    (total : ∑ i ∈ I, s i ≤ 2 * (I.card : ℝ) * M)
    {j : ι} (hj : j ∈ I) :
    |s j| ≤ 4 * (I.card : ℝ) * M := by
  have h := single_le_sum (f := fun i => s i + 2*M)
    (fun i hi => show 0 ≤ s i + 2*M by linarith [low i hi]) hj
  rw [sum_add_distrib, sum_const, nsmul_eq_mul] at h
  change s j + 2*M ≤ _ at h
  have sz : (1 : ℝ) ≤ I.card := by
    exact_mod_cast (show 1 ≤ I.card from card_pos.mpr ⟨j, hj⟩)
  refine abs_le.mpr ⟨?_, ?_⟩
  · linarith [low j hj, mul_le_mul_of_nonneg_right sz nn]
  · linarith

/-- A coordinate is the difference of consecutive prefix sums. -/
theorem identify {a b : ℕ} {k x : ℝ} (pos : 0 < k)
    (ha : |x - (2 * (a : ℝ) - 1) * k| ≤ k / 2)
    (hb : |x - (2 * (b : ℝ) - 1) * k| ≤ k / 2) :
    a = b := by
  obtain ⟨la, ua⟩ := abs_le.mp ha
  obtain ⟨lb, ub⟩ := abs_le.mp hb
  rcases lt_trichotomy a b with h | h | h
  · have hs : (a : ℝ) + 1 ≤ b := by exact_mod_cast Nat.succ_le_of_lt h
    linarith [mul_le_mul_of_nonneg_right hs pos.le]
  · exact h
  · have hs : (b : ℝ) + 1 ≤ a := by exact_mod_cast Nat.succ_le_of_lt h
    linarith [mul_le_mul_of_nonneg_right hs pos.le]

/-- Slicing replaces one dimension by at most one cube side's worth of children. -/
theorem capacity {ι : Type*} (J : Finset ι) {H s : ℕ}
    (branch : J.card ≤ H + 1) (counts : ι → ℕ)
    (bound : ∀ i ∈ J, counts i ≤ (H+1)^s) :
    ∑ i ∈ J, counts i ≤ (H+1)^(s+1) := by
  calc
    _ ≤ ∑ _i ∈ J, (H+1)^s := sum_le_sum bound
    _ = J.card * (H+1)^s := by rw [sum_const, smul_eq_mul]
    _ ≤ (H+1) * (H+1)^s := Nat.mul_le_mul_right _ branch
    _ = _ := by rw [pow_succ, mul_comm]

#print axioms midpoint
#print axioms slack
#print axioms individual
#print axioms identify
#print axioms capacity

end GridFaces
