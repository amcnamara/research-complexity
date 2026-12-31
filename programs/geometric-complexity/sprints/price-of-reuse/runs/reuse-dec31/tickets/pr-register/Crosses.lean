import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Selected loss and interval implications for the register experiment. -/

namespace RegisterCrosses

/-- Observing a whole segment at the old endpoint, including all ties,
requires a strict sign. The parameter of the segment runs from zero to one. -/
theorem preserve (a b J τ : ℝ) (hτ : 0 < τ)
    (h : ∀ x : ℝ, 0 ≤ x → x ≤ 1 → τ * (a - J*b) * x ≤ 0 → x = 0) :
    J*b < a := by
  by_contra! he
  exact one_ne_zero (h 1 zero_le_one le_rfl
    (by simpa only [mul_one] using mul_nonpos_of_nonneg_of_nonpos hτ.le (sub_nonpos.mpr he)))

/-- Main segment lower bound at a mismatching bit, including the close. -/
theorem separation (C G : ℝ) (hc : 0 ≤ C)
    (u v : ℝ) (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1) (hne : u ≠ v) :
    C + 4*G ≤ ((1 - 4*u)*C + (4 - 8*u)*G) * (v - u) := by
  rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;> first | contradiction | linarith

/-- The current scales need not agree. Earlier mask mismatches in both
directions overwhelm both upper bounds on the diagonals. -/
theorem saturation (M T c d a b forward reverse : ℝ)
    (hm : 0 < M) (hc : 0 < c) (hd : 0 < d)
    (ha : 0 < a) (hb : 0 < b)
    (hA : a ≤ M*T*c) (hB : b ≤ M*T*d)
    (hf : M*c ≤ forward) (hr : M*T^2*d < reverse) :
    min 1 (forward*reverse / (a*b)) = 1 := by
  have hbound : a*b < forward*reverse := calc
    a*b ≤ (M*T*c)*(M*T*d) := mul_le_mul hA hB hb.le (ha.le.trans hA)
    _ = M*c*(M*T^2*d) := by ring
    _ < M*c*reverse := mul_lt_mul_of_pos_left hr (mul_pos hm hc)
    _ ≤ forward*reverse := mul_le_mul_of_nonneg_right hf
      ((mul_nonneg (mul_nonneg hm.le (sq_nonneg T)) hd.le).trans hr.le)
  exact min_eq_left ((one_le_div (mul_pos ha hb)).mpr hbound.le)

/-- If three distinct intervals in left to right order meet a point as
an endpoint, the middle interval would have length zero. -/
theorem two_exceptions (u v s t w z p : ℕ)
    (hu : u < v) (hs : s < t) (hw : w < z)
    (hvs : v ≤ s) (htw : t ≤ w)
    (hl : p = u ∨ p = v) (hr : p = w ∨ p = z) : False := by
  rcases hl with rfl | rfl <;> rcases hr with h | h <;> omega

/-- The shared nonnegative variable at the specified price represents its
gap exactly, and its largest feasible value is one on all the marked probes. -/
theorem shared_witness (a b c : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c)
    (hit : a = 1 ∨ b = 1 ∨ c = 1) :
    min a (min b c) = 1 ∧ ∀ v : ℝ, v ≤ min a (min b c) →
      0 ≤ a - v ∧ v + (a - v) = a := by
  have h : min a (min b c) = 1 := by
    refine le_antisymm ?_ (le_min ha (le_min hb hc))
    rcases hit with rfl | rfl | rfl
    · exact min_le_left _ _
    · exact (min_le_right _ _).trans (min_le_left _ _)
    · exact (min_le_right _ _).trans (min_le_right _ _)
  refine ⟨h, fun v hv => ?_⟩
  exact ⟨sub_nonneg.mpr (hv.trans (min_le_left _ _)), by ring⟩

#print axioms preserve
#print axioms separation
#print axioms saturation
#print axioms two_exceptions
#print axioms shared_witness

end RegisterCrosses
