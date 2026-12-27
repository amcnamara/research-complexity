import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Loss of one-hit mass and binary translates. Geometry is in planes.md. -/
namespace FacePlanes
open Finset

theorem manyHits {I : Type} [Fintype I] (x e : I → ℚ)
    (h : 2 ≤ ∑ i, e i) (budget : ∑ i, x i * e i ≤ 1) :
    ∑ i, x i * e i ≤ ∑ i, (1-x i) * e i := by
  simp only [sub_mul, one_mul, sum_sub_distrib]
  linarith

/-- Sum the three loss estimates on indices whose projections fail
to span the plane. The sum of deficits on just those indices suffices. -/
theorem missing {I : Type} [Fintype I] (x y z w : I → ℚ) (D : ℚ)
    (nn : ∀ i, 0 ≤ x i) (few : ∀ i, y i + z i + w i ≤ 2)
    (dy : ∑ i, x i * (1-y i) ≤ D) (dz : ∑ i, x i * (1-z i) ≤ D)
    (dw : ∑ i, x i * (1-w i) ≤ D) (deficit : ∑ i, (1-x i) ≤ D) :
    (Fintype.card I : ℚ) ≤ 4*D := by
  have h := sum_le_sum (s := univ) (fun i _ =>
    show (1 : ℚ) ≤ x i * (1-y i) + x i * (1-z i) + x i * (1-w i) + (1-x i) by
      nlinarith [mul_le_mul_of_nonneg_left (few i) (nn i)])
  simp only [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at h
  linarith

theorem heavy {z : ℚ} (zlt : 8*z < 3) {a s : ℕ} (tall : 1 ≤ a)
    (bound : (8-8*z)*s ≤ 1+(15-7*z)*a) : 3*s < 8*a := by
  by_contra! h
  have hp : 0 < 8-8*z := by linarith
  by_cases ha : a = 1
  · have hs : (3 : ℚ) ≤ s := by exact_mod_cast (show 3 ≤ s by omega)
    rw [ha, Nat.cast_one] at bound
    linarith [mul_le_mul_of_nonneg_left hs hp.le]
  · have hs : (8 : ℚ)*a ≤ 3*s := by exact_mod_cast h
    have h₂ : (2 : ℚ) ≤ a := by exact_mod_cast (show 2 ≤ a by omega)
    have h₃ : (3 : ℚ) / 2 < 19-43*z := by linarith
    have h₄ := mul_lt_mul_of_pos_right h₃ (show (0 : ℚ) < a by linarith)
    linarith [mul_le_mul_of_nonneg_left hs hp.le]

/-- On a translate let x,y be binary observations. The sign is
encoded by reflecting y when its linear part is opposite to x. -/
theorem sameBits {I : Type} (x y : I → ℤ)
    (ybit : ∀ i, y i = 0 ∨ y i = 1)
    (varies : ∃ a b, x a = 0 ∧ x b = 1)
    (parallel : ∀ i j, x i - x j = y i - y j) : ∀ i, x i = y i := by
  obtain ⟨a,b,ha,hb⟩ := varies
  intro i
  have hab := parallel a b
  have hai := parallel a i
  have h₁ := ybit a
  have h₂ := ybit b
  omega

#print axioms manyHits
#print axioms missing
#print axioms heavy
#print axioms sameBits
end FacePlanes
