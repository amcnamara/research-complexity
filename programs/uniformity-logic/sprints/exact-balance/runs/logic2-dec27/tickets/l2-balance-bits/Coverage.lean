import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BalanceBits
open Finset

/-- The coverage after subtracting the first-to-last step function
can decrease by at most err per residue. Start at a witnessed excess. -/
theorem propagate (f : ℕ → ℝ) (m : ℕ) (b err : ℝ)
    (start : b ≤ f 0 + err)
    (step : ∀ i < m, f i ≤ f (i+1) + err) :
    ∀ i ≤ m, b ≤ f i + ((i:ℝ)+1)*err := by
  intro i
  induction i with
  | zero => intro; simpa using start
  | succ i ih =>
    intro hi
    rw [Nat.cast_succ]
    linarith [step i hi, ih (by omega)]

/-- A positive integer gap between the number of residues and
the coverage budget bounds the mass of the witnessed excess. -/
theorem excess (f : ℕ → ℝ) (m : ℕ) (b cap err : ℝ)
    (hb : 0 ≤ b) (he : 0 ≤ err) (gap : cap + 1 ≤ (m:ℝ))
    (start : b ≤ f 0 + err)
    (step : ∀ i < m, f i ≤ f (i+1) + err)
    (total : ∑ i ∈ range m, f i ≤ cap*b + err) :
    b ≤ (1 + (m:ℝ)*((m:ℝ)+1))*err := by
  have h : ∑ _i ∈ range m, (b - ((m:ℝ)+1)*err) ≤ ∑ i ∈ range m, f i := by
    refine sum_le_sum ?_
    intro i hi
    have le := (mem_range.mp hi).le
    have hm : (i:ℝ) ≤ m := by exact_mod_cast le
    have q := mul_le_mul_of_nonneg_right (add_le_add_left hm 1) he
    linarith [propagate f m b err start step i le]
  rw [sum_const, card_range, nsmul_eq_mul] at h
  linarith [mul_le_mul_of_nonneg_right gap hb]

/-- Approximate cancellation up to the retained violation. -/
theorem prefixCut (mass src dst weak strict err : ℝ)
    (witness : mass + strict ≤ weak) (forward : dst ≤ src + err)
    (target : weak ≤ dst + err) (source : src ≤ strict + err) :
    mass ≤ 3 * err := by linarith

#print axioms propagate
#print axioms excess
#print axioms prefixCut
end BalanceBits
