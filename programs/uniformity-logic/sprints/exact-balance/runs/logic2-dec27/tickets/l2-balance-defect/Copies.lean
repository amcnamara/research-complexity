import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Counting named placements after adding separate copies of a strip. -/

namespace Defect
open Finset

variable {I D O : Type} [Fintype D]

/-- With the deletion fixed, each surviving placement is multiplied
by the independent choices of a copy for each of p components. -/
theorem liftCount [DecidableEq I] (base : Finset I) (live : D → Finset I)
    (target : D → Finset O) (p T : ℕ)
    (lift : D → (I × (Fin p → Fin T)) → O)
    (half : ∀ i ∈ base, Fintype.card D ≤ 2 * (univ.filter (fun d => i ∈ live d)).card)
    (ok : ∀ d x, x.1 ∈ live d → lift d x ∈ target d)
    (inj : ∀ d, Set.InjOn (lift d) ↑((live d) ×ˢ (univ : Finset (Fin p → Fin T)))) :
    Fintype.card D * base.card * T^p ≤ 2 * ∑ d, (target d).card := by
  classical
  have single (d : D) : (live d).card * T^p ≤ (target d).card := by
    have h := card_le_card_of_injOn (lift d)
      (show Set.MapsTo (lift d) ↑((live d) ×ˢ (univ : Finset (Fin p → Fin T))) ↑(target d)
        from fun x hx => ok d x (mem_product.mp hx).1) (inj d)
    simpa [Fintype.card_pi] using h
  have count : (∑ i ∈ base, (univ.filter (fun d => i ∈ live d)).card)
      ≤ ∑ d, (live d).card := by
    simp only [card_filter]
    rw [sum_comm]
    refine sum_le_sum fun d _ => ?_
    rw [← card_filter]
    exact card_le_card (fun i hi => (mem_filter.mp hi).2)
  have h := sum_le_sum half
  rw [sum_const, smul_eq_mul, ← mul_sum, mul_comm base.card] at h
  calc
    _ ≤ (2 * ∑ d, (live d).card) * T^p :=
      Nat.mul_le_mul_right _ (h.trans (Nat.mul_le_mul_left _ count))
    _ = 2 * ∑ d, (live d).card * T^p := by rw [mul_assoc, sum_mul]
    _ ≤ _ := Nat.mul_le_mul_left _ (sum_le_sum (fun d _ => single d))

/-- Low-dependency placements have signed mass at least zero after
averaging the edge labels. The other placements need domination. -/
theorem repair (lo hi : ℝ) {α : Type} [Fintype α]
    (contrib raw corrected : α → ℝ) (w : α → ℝ) (G R : ℝ)
    (hlo : 0 ≤ lo) (hG : 0 ≤ G) (hR : 0 ≤ R)
    (hhi : hi = ∑ a, w a * contrib a)
    (pos : ∀ a, 0 ≤ w a)
    (bound : ∀ a, -(G * raw a) ≤ contrib a)
    (lift : ∀ a, R * raw a ≤ 2 * corrected a) :
    0 ≤ R * (lo + hi) + 2 * G * (∑ a, w a * corrected a) := by
  rw [hhi, mul_add, add_assoc, mul_sum, mul_sum, ← sum_add_distrib]
  refine add_nonneg (mul_nonneg hR hlo) (sum_nonneg fun a _ => ?_)
  have b := mul_le_mul_of_nonneg_left (bound a) hR
  have l := mul_le_mul_of_nonneg_left (lift a) hG
  have h : 0 ≤ R * contrib a + 2 * G * corrected a := by linarith
  convert mul_nonneg (pos a) h using 1
  ring

/-- The signed scalar vanishes and the true correction scalar is
bounded. The scale R is the number of choices of copies. -/
theorem score (R G q U : ℝ) (hR : 0 < R) (hG : 0 < G)
    (hq : 0 < q) (hU : q ≤ U) :
    0 < (R * 0 + 2 * G * q) / (R + 2 * G) ∧
      (R * 0 + 2 * G * q) / (R + 2 * G) ≤ 2 * G * U / R := by
  rw [mul_zero, zero_add]
  have a := mul_pos (show (0:ℝ) < 2 by norm_num) hG
  exact ⟨div_pos (mul_pos a hq) (add_pos hR a),
    (div_le_div_of_nonneg_left (mul_pos a hq).le hR (le_add_of_nonneg_right a.le)).trans
      (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hU a.le) hR.le)⟩

#print axioms liftCount
#print axioms repair
#print axioms score
end Defect
