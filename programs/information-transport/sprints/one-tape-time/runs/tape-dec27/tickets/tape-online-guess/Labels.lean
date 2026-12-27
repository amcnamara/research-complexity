import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring

/-! Overlapping monochromatic rectangles indexed by a shared equality label.
    Weights can be zero. There is no uniqueness-of-label assumption. -/
namespace TapeGuess
open Finset
variable {L X Y : Type} [Fintype L] [Fintype X] [Fintype Y]

theorem label_sum (a b : L → ℝ) (R : ℝ) (hr : 0 ≤ R)
    (pa : ∀ l, 0 ≤ a l) (pb : ∀ l, 0 ≤ b l) (cap : ∀ l, a l * b l ≤ R)
    (A B : ℝ) (ha : ∑ l, a l ≤ A) (hb : ∑ l, b l ≤ B) :
    (∑ l, a l * b l)^2 ≤ A * (R * B) := by
  have cs := sum_sq_le_sum_mul_sum_of_sq_eq_mul univ
    (r := fun l ↦ a l * b l) (f := a) (g := fun l ↦ a l * b l ^ 2)
    (fun l _ ↦ pa l) (fun l _ ↦ mul_nonneg (pa l) (sq_nonneg _))
    (fun l _ ↦ by ring)
  have bound : ∑ l, a l * b l ^ 2 ≤ R * B := by
    apply le_trans _ (mul_le_mul_of_nonneg_left hb hr)
    rw [mul_sum]
    refine sum_le_sum fun l _ ↦ ?_
    rw [sq, ← mul_assoc]
    exact mul_le_mul_of_nonneg_right (cap l) (pb l)
  exact cs.trans (mul_le_mul ha bound
    (sum_nonneg fun l _ ↦ mul_nonneg (pa l) (sq_nonneg _))
    ((sum_nonneg fun l _ ↦ pa l).trans ha))

noncomputable def mass (w : X → ℝ) (m : X → L → ℝ) (l : L) :=
  ∑ x, w x * m x l

theorem incidence (w : X → ℝ) (m : X → L → ℝ)
    (pw : ∀ x, 0 ≤ w x) (total : ∑ x, w x = 1)
    (A : ℝ) (bound : ∀ x, ∑ l, m x l ≤ A) :
    ∑ l, mass w m l ≤ A := by
  unfold mass
  rw [sum_comm]
  calc
    _ ≤ ∑ x, w x * A := by
      refine sum_le_sum fun x _ ↦ ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (bound x) (pw x)
    _ = A := by rw [← sum_mul, total, one_mul]

theorem covered_mass (w : X → ℝ) (v : Y → ℝ) (u : X → L → ℝ) (z : Y → L → ℝ)
    (c : X → Y → ℝ) (pw : ∀ x, 0 ≤ w x) (pv : ∀ y, 0 ≤ v y)
    (tw : ∑ x, w x = 1) (tv : ∑ y, v y = 1)
    (pu : ∀ x l, 0 ≤ u x l) (pz : ∀ y l, 0 ≤ z y l) (pc : ∀ x y, 0 ≤ c x y)
    (cover : ∀ x y, c x y ≤ ∑ l, u x l * z y l)
    (R A B : ℝ) (hr : 0 ≤ R) (cap : ∀ l, mass w u l * mass v z l ≤ R)
    (left : ∀ x, ∑ l, u x l ≤ A) (right : ∀ y, ∑ l, z y l ≤ B) :
    (∑ x, ∑ y, w x * v y * c x y)^2 ≤ A * (R * B) := by
  have upper : (∑ x, ∑ y, w x * v y * c x y) ≤ ∑ l, mass w u l * mass v z l := by
    calc
      _ ≤ ∑ x, ∑ y, w x * v y * ∑ l, u x l * z y l :=
        sum_le_sum fun x _ ↦ sum_le_sum fun y _ ↦
          mul_le_mul_of_nonneg_left (cover x y) (mul_nonneg (pw x) (pv y))
      _ = _ := by
        unfold mass
        simp only [mul_sum]
        rw [sum_comm (f := fun l y ↦ (∑ x, w x * u x l) * (v y * z y l))]
        rw [sum_comm (f := fun x y ↦ ∑ l, w x * v y * (u x l * z y l))]
        refine sum_congr rfl fun y _ ↦ ?_
        simp only [sum_mul]
        rw [sum_comm]
        exact sum_congr rfl fun l _ ↦ sum_congr rfl fun x _ ↦ by ring
  have low : 0 ≤ ∑ x, ∑ y, w x * v y * c x y :=
    sum_nonneg fun x _ ↦ sum_nonneg fun y _ ↦
      mul_nonneg (mul_nonneg (pw x) (pv y)) (pc x y)
  exact (pow_le_pow_left₀ low upper 2).trans
    (label_sum _ _ R hr
      (fun l ↦ sum_nonneg fun x _ ↦ mul_nonneg (pw x) (pu x l))
      (fun l ↦ sum_nonneg fun y _ ↦ mul_nonneg (pv y) (pz y l))
      cap A B (incidence w u pw tw A left) (incidence v z pv tv B right))

#print axioms label_sum
#print axioms incidence
#print axioms covered_mass
end TapeGuess
