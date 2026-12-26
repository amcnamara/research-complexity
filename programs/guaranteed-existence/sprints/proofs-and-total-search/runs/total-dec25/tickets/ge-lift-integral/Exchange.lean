import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Swap stability for a cut and a total-variation bound on the hole score. -/
namespace Exchange
open Finset
noncomputable section

/-- Equation (13), given factorization of the paired weight. -/
theorem corner {X Y : Type*} (r : X → ℝ) (s : Y → ℝ) (a : X → Y → ℝ)
    (factor : ∀ x y, a x y = r x * s y) (x x' : X) (y y' : Y) :
    a x y * a x' y' = a x' y * a x y' := by
  simp only [factor]
  ring

/-- The sum norm error when taking two independent copies. -/
theorem twoCopies {X : Type*} [Fintype X] (p q : X → ℝ)
    (p0 : ∀ x, 0 ≤ p x) (q0 : ∀ x, 0 ≤ q x) :
    ∑ z : X × X, |p z.1 * p z.2 - q z.1 * q z.2| ≤
      ((∑ x, p x)+(∑ x, q x)) * (∑ x, |p x-q x|) := by
  rw [Fintype.sum_prod_type]
  have step (x y : X) : |p x * p y - q x * q y| ≤
        p x * |p y-q y| + |p x-q x| * q y := by
    rw [show p x * p y - q x * q y = p x*(p y-q y)+(p x-q x)*q y by ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg (p0 x), abs_of_nonneg (q0 y)]
  refine (sum_le_sum (fun x _ => sum_le_sum (s := univ) (fun y _ => step x y))).trans ?_
  simp only [sum_add_distrib, ← mul_sum, ← sum_mul]
  exact le_of_eq (by ring)

/-- If q is the product comparison, p close to q must nearly survive the
exchange. Here f exchanges the first coordinates of two sampled pairs. -/
theorem swapCost {X : Type*} [Fintype X] (p q : X → ℝ)
    (p0 : ∀ x, 0 ≤ p x) (q0 : ∀ x, 0 ≤ q x)
    (pn : ∑ x, p x = 1) (qn : ∑ x, q x = 1)
    (f : (X × X) ≃ (X × X))
    (invariant : ∀ z, q (f z).1 * q (f z).2 = q z.1 * q z.2) :
    ∑ z : X × X, |p z.1 * p z.2 - p (f z).1 * p (f z).2| ≤
       4 * ∑ x, |p x-q x| := by
  let e := fun z : X × X => |p z.1 * p z.2 - q z.1 * q z.2|
  have each (z : X × X) :
      |p z.1 * p z.2 - p (f z).1 * p (f z).2| ≤ e z + e (f z) := by
    dsimp [e]
    rw [invariant, abs_sub_comm (p (f z).1 * p (f z).2)]
    exact abs_sub_le _ _ _
  refine (sum_le_sum (fun z _ => each z)).trans ?_
  rw [sum_add_distrib, Equiv.sum_comp f e]
  have T := twoCopies p q p0 q0
  rw [pn, qn] at T
  dsimp [e]
  linarith

/-- Positive capped charge at a word. -/
theorem reward (x y h a : ℝ) (a0 : 0 ≤ a) :
    a * min x h - a * min y h ≤ a * max (x-y) 0 := by
  rw [← mul_sub]
  apply mul_le_mul_of_nonneg_left _ a0
  rcases le_total y h with L | L
  · rw [min_eq_left L]
    exact le_trans (show min x h-y ≤ x-y by linarith [min_le_left x h]) (le_max_left _ _)
  rw [min_eq_right L]
  exact (sub_nonpos.mpr (min_le_right x h)).trans (le_max_right _ _)

/-- For equal masses a loss per removed unit of a and per added unit
of 1-a gives exactly a TV bound, irrespective of the sizes of the laws. -/
theorem tvLoss {X : Type*} (I : Finset X) (p q before after : X → ℝ) (a : ℝ)
    (mass : ∑ x ∈ I, p x = ∑ x ∈ I, q x)
    (localCost : ∀ x ∈ I, before x - after x ≤
        a * max (p x-q x) 0 + (1-a)*max (q x-p x) 0) :
    (∑ x ∈ I, before x) - (∑ x ∈ I, after x) ≤
        (∑ x ∈ I, |p x-q x|) / 2 := by
  have point (x : X) (hx : x ∈ I) :
      before x - after x ≤ |p x - q x| / 2 + (a-1/2)*(p x - q x) := by
    refine (localCost x hx).trans (le_of_eq ?_)
    rcases le_total (p x) (q x) with t | t
    · rw [abs_of_nonpos (sub_nonpos.mpr t), max_eq_right (sub_nonpos.mpr t),
          max_eq_left (sub_nonneg.mpr t)]
      ring
    rw [abs_of_nonneg (sub_nonneg.mpr t), max_eq_left (sub_nonneg.mpr t),
        max_eq_right (sub_nonpos.mpr t)]
    ring
  have b := sum_le_sum point
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, sum_sub_distrib, mass,
      sub_self, mul_zero, add_zero] at b
  simp only [div_eq_mul_inv, ← sum_mul] at b ⊢
  exact b

end
end Exchange
#print axioms Exchange.corner
#print axioms Exchange.twoCopies
#print axioms Exchange.swapCost
#print axioms Exchange.reward
#print axioms Exchange.tvLoss
