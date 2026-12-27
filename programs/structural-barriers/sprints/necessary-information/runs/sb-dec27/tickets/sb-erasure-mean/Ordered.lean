import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Products of nonnegative response functions sharing an order. -/
namespace MeanOrdered
open Finset

variable {I X : Type} [Fintype X]

def avg (f : X → ℚ) := (∑ x, f x) / (Fintype.card X : ℚ)

theorem pair [Nonempty X] (f g : X → ℚ)
    (same : ∀ x y, (f x - f y)*(g x - g y) ≥ 0) :
    avg f * avg g ≤ avg (fun x => f x * g x) := by
  have h : 0 ≤ ∑ x, ∑ y, (f x - f y)*(g x - g y) :=
    sum_nonneg (fun x _ => sum_nonneg (fun y _ => same x y))
  simp only [sub_mul, mul_sub, sum_sub_distrib, sum_const, card_univ,
    nsmul_eq_mul, ← Finset.mul_sum, ← Finset.sum_mul] at h
  have hc : (0 : ℚ) < Fintype.card X := by exact_mod_cast Fintype.card_pos
  unfold avg
  rw [div_mul_eq_mul_div, div_le_div_iff_of_pos_right hc, mul_div_assoc',
    div_le_iff₀ hc]
  linarith only [h]

/-- One shared uniform argument dominates separate independent arguments. -/
theorem together [Nonempty X] (J : Finset I) (w : X → ℕ) (f : I → X → ℚ)
    (nn : ∀ i x, 0 ≤ f i x)
    (ord : ∀ i x y, w x ≤ w y → f i x ≤ f i y) :
    (∏ i ∈ J, avg (f i)) ≤ avg (fun x => ∏ i ∈ J, f i x) := by
  classical
  induction J using Finset.induction_on with
  | empty =>
    have hc : (0 : ℚ) < Fintype.card X := by exact_mod_cast Fintype.card_pos
    simp [avg, div_self hc.ne']
  | @insert i J hi ih =>
    simp only [prod_insert hi]
    have pos : 0 ≤ avg (f i) :=
      div_nonneg (sum_nonneg fun x _ => nn i x) (Nat.cast_nonneg _)
    apply (mul_le_mul_of_nonneg_left ih pos).trans
    apply pair
    intro x y
    have mono (a b : X) (le : w a ≤ w b) :
        ∏ j ∈ J, f j a ≤ ∏ j ∈ J, f j b :=
      prod_le_prod (fun j _ => nn j a) (fun j _ => ord j a b le)
    rcases le_total (w x) (w y) with h|h
    · exact mul_nonneg_of_nonpos_of_nonpos
        (sub_nonpos.mpr (ord i x y h)) (sub_nonpos.mpr (mono x y h))
    · exact mul_nonneg (sub_nonneg.mpr (ord i y x h))
        (sub_nonneg.mpr (mono y x h))

#print axioms pair
#print axioms together
end MeanOrdered
