import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConflictCover

/-- Restrict columns at the pivots, then reweight the surviving coordinates
without changing the defect allowance. The scale is specified by its product. -/
theorem normalize (B D a x c : ℝ) (ha : 0 ≤ a) (hd : 0 ≤ D)
    (h : x + a ≤ B) (hc : 0 ≤ c) (scale : c * (B + D - a) = B + D)
    (pos : 0 < B + D - a) :
    1 ≤ c ∧ c*x ≤ B ∧ B + D - c*x = c * (B + D - (a + x)) := by
  have one : 1 ≤ c := by
    by_contra! lt
    linarith [mul_lt_mul_of_pos_right lt pos]
  refine ⟨one, ?_, ?_⟩
  · linarith [mul_le_mul_of_nonneg_left h hc, mul_le_mul_of_nonneg_right one hd]
  · linarith

/-- The padding factor is common to the entire menu, including slots that lose.
The final equality recovers the original entry up to row scaling. -/
theorem recover (B D a x c support defect : ℝ)
    (scale : c * (B + D - a) = B + D) (hs : support ≤ B) (hd : defect ≤ D) :
    0 ≤ B + D - (support + defect) ∧
    support + defect - c*x + (B + D - (support + defect)) =
      c * (B + D - (a + x)) := by
  constructor <;> linarith

/-- w = base + z. On a piece of small diameter modulo the common space,
the variation of z is bounded by err. Use one maximizer of base per piece. -/
theorem replace (A : Type) (w base z : A → ℝ) (best q : A) (top tol err : ℝ)
    (split : ∀ p, w p = base p + z p)
    (chosen : base q ≤ base best) (variation : z q - z best ≤ err)
    (contact : top - w q ≤ tol) : top - w best ≤ tol + err := by
  linarith [split q, split best]

/-- A support cost from the same lift and the same points across a whole
family of menus. Subtract the least value on the piece in each factor. -/
theorem residual (h d m v a : ℝ) (hv : m ≤ v) (ha : 0 ≤ a) :
    0 ≤ a * (v-m) ∧ (h+d-a*m) - a*(v-m) = h+d-a*v := by
  exact ⟨mul_nonneg ha (sub_nonneg.mpr hv), by ring⟩

#print axioms normalize
#print axioms recover
#print axioms replace
#print axioms residual

/-- The two opposite support slacks give the constant on every lifted
column. The statement here concerns their scalar evaluations. -/
theorem constant (plus minus score a b extra : ℝ)
    (width : 0 < plus + minus) (ha : a = plus - score)
    (hb : b = minus + score) (he : 0 ≤ extra) :
    0 ≤ extra / (plus + minus) ∧
    extra / (plus + minus) * (a + b) = extra := by
  refine ⟨div_nonneg he width.le, ?_⟩
  rw [show a + b = plus + minus by linarith]
  exact div_mul_cancel₀ _ width.ne'

#print axioms constant

end ConflictCover
