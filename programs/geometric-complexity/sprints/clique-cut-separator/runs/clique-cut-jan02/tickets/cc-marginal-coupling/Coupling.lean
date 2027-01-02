import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Push

namespace MarginalCoupling

/-- Averaging the two integral corrections recovers the intended reading. -/
theorem correction (q d a move c e : ℝ) :
    let r := (1+e-c)*q+c*d-e*a
    (1-(e-c))*(r+(e-c)*move) + (e-c)*(r+(e-c-1)*move) = r := by
  dsimp
  ring

/-- The deficient mask remains funded after either rounding. -/
theorem deficit (e c t d step : ℝ)
    (h : 0 ≤ c) (hstep : step ≤ 1)
    (ht : c*t = 1) (hd : 4*t ≤ d) :
    0 ≤ (1+e-c)*(-1)+c*d-e*0+(e-c-step) := by
  linarith [mul_le_mul_of_nonneg_left hd h]

/-- After rounding, it is enough for a tight atom to cover the
    scaled column weight with one unit of reserve. -/
theorem reserve (q d a e c step move : ℝ)
    (hc : 0 ≤ c) (h : 0 ≤ e-c) (hu : e-c ≤ 1)
    (hs : 0 ≤ step) (hs' : step ≤ 1)
    (hn : 0 ≤ q) (hd : 0 ≤ d) (hr : 1+e*a ≤ q)
    (hm : -1 ≤ move) (hm' : move ≤ 1) :
    0 ≤ (1+e-c)*q+c*d-e*a+(e-c-step)*move := by
  have hlow : -1 ≤ (e-c-step)*move := by
    rcases le_total 0 (e-c-step) with ha | ha
    · linarith [mul_le_mul_of_nonneg_left hm ha]
    · linarith [mul_le_mul_of_nonpos_left hm' ha]
  linarith [mul_nonneg h hn, mul_nonneg hc hd]

/-- Use the same affine test on the signed point and on both rounded laws. -/
theorem comparison (q d a move c e : ℝ) (hb : q < 0)
    (h : 0 ≤ e-c) (hu : e-c ≤ 1)
    (h0 : 0 ≤ (1+e-c)*q+c*d-e*a+(e-c)*move)
    (h1 : 0 ≤ (1+e-c)*q+c*d-e*a+(e-c-1)*move) :
    e*a < c*d := by
  have hx := add_nonneg (mul_nonneg (sub_nonneg.mpr hu) h0) (mul_nonneg h h1)
  rw [correction q d a move c e] at hx
  linarith [mul_neg_of_pos_of_neg (show 0 < 1+e-c by linarith) hb]

/-- A physical column score must win against all tight competitors at once.
    Nonnegative multipliers may depend arbitrarily on the failed point. -/
theorem physical {I W : Type*} [Fintype I] [Nonempty I]
    (score : I → W → ℝ) (l : I → ℝ)
    (hn : ∀ i w, 0 ≤ score i w) (hl : ∀ i, 0 ≤ l i)
    (tight : W → Prop) (d : W) (c e : ℝ) (he : 0 < e)
    (hp : Fintype.card I * c ≤ e)
    (h : ∀ a, tight a →
      e*(∑ i, l i * score i a) < c*(∑ i, l i * score i d)) :
    ∃ i, ∀ a, tight a → score i a < score i d := by
  classical
  by_contra! wrong
  have step : ∀ i, e * (l i * score i d) < c * (∑ j, l j * score j d) := by
    intro i
    obtain ⟨a, ha, hle⟩ := wrong i
    have small := Finset.single_le_sum
        (f := fun j => l j * score j a)
        (fun j _ => mul_nonneg (hl j) (hn j a)) (Finset.mem_univ i)
    exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left
      ((mul_le_mul_of_nonneg_left hle (hl i)).trans small) he.le) (h a ha)
  have hsum := Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun i _ => step i)
  rw [← Finset.mul_sum, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
      ← mul_assoc] at hsum
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_right hp
    (Finset.sum_nonneg (fun j _ => mul_nonneg (hl j) (hn j d))))) hsum

#print axioms correction
#print axioms deficit
#print axioms reserve
#print axioms comparison
#print axioms physical
end MarginalCoupling
