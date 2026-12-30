import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Translate
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The extension principle in fibers.md. G is the translated binary fiber,
I any finite collection of character labels, possibly with aliases.
No linear independence of the restricted labels is assumed.
-/

namespace Pooled

open Finset

variable {G I : Type} [AddCommGroup G] [Fintype G] [Fintype I]

theorem inner (f g : G → ℝ)
    (h : ∀ x y, f (x+y) = f x * f y)
    (k : ∀ x y, g (x+y) = g x * g y)
    (hf : ∀ x, f x * f x = 1)
    (hg : ∀ x, g x * g x = 1) :
    (∑ x, f x * g x) = (if f = g then (Fintype.card G : ℝ) else 0) := by
  classical
  split_ifs with eq
  · subst g
    simp [hf]
  obtain ⟨z, hz⟩ := Function.ne_iff.mp eq
  have hz' : f z * g z ≠ 1 := by
    intro e
    apply hz
    calc
      f z = f z * (g z * g z) := by rw [hg, mul_one]
      _ = g z := by rw [← mul_assoc, e, one_mul]
  have e : (f z * g z) * ∑ x, f x * g x = ∑ x, f x * g x := by
    calc
      _ = ∑ x, f (x+z) * g (x+z) := by
        rw [mul_sum]
        apply sum_congr rfl
        intro x _
        rw [h, k]
        ring
      _ = _ := Equiv.sum_comp (Equiv.addRight z) (fun x ↦ f x * g x)
  have t : (f z * g z - 1) * (∑ x, f x * g x) = 0 := by
    rw [sub_mul, one_mul, e, sub_self]
  exact (mul_eq_zero.mp t).resolve_left (sub_ne_zero.mpr hz')

theorem extend (χ : I → G → ℝ) (coeff ev : I → ℝ)
    (add : ∀ i x y, χ i (x+y) = χ i x * χ i y)
    (unit : ∀ i x, χ i x * χ i x = 1)
    (zero : ∀ x, (∑ i, coeff i * χ i x) = 0)
    (compatible : ∀ i j, χ i = χ j → ev i = ev j) :
    (∑ i, coeff i * ev i) = 0 := by
  classical
  have oneclass (j : I) : (∑ i ∈ univ.filter (fun i ↦ χ i = χ j), coeff i) = 0 := by
    have total : (∑ i ∈ univ.filter (fun i ↦ χ i = χ j), coeff i) *
        (Fintype.card G : ℝ) = 0 := by
      calc
        _ = ∑ i, coeff i * ∑ x, χ i x * χ j x := by
          rw [sum_filter, sum_mul]
          apply sum_congr rfl
          intro i _
          rw [inner _ _ (add i) (add j) (unit i) (unit j)]
          split_ifs <;> simp
        _ = ∑ x, (∑ i, coeff i * χ i x) * χ j x := by
          simp_rw [mul_sum, sum_mul, mul_assoc]
          rw [sum_comm]
        _ = 0 := by simp [zero]
    exact (mul_eq_zero.mp total).resolve_right (by exact_mod_cast Fintype.card_ne_zero)
  rw [← sum_fiberwise_of_maps_to (s := univ) (t := univ.image χ)
    (g := χ) (fun i hi ↦ mem_image_of_mem χ hi)]
  apply sum_eq_zero
  intro f hf
  obtain ⟨j, _, rfl⟩ := mem_image.mp hf
  calc
    _ = ∑ i ∈ univ.filter (fun i ↦ χ i = χ j), coeff i * ev j := by
      apply sum_congr rfl
      intro i hi
      rw [compatible i j (mem_filter.mp hi).2]
    _ = 0 := by rw [← sum_mul, oneclass, zero_mul]

/- The scalar entry after the two shears in (13).
    a is the entry of V U. b is the corresponding entry of PᵀP.
    c is the parity-marker difference. -/
def bit : Bool → ℝ
  | true => 1
  | false => 0

def dif (x y : Bool) := bit (xor x y)
def sign (x : Bool) := 1 - 2 * bit x

theorem telescope (x y q r : Bool) :
    dif q r = dif x y + sign x * sign y * dif (xor x q) (xor y r) := by
  cases x <;> cases y <;> cases q <;> cases r <;> norm_num [sign, dif, bit, xor]

theorem shear (x y c : Bool) (a b : ℝ) :
    dif x y * a + bit (xor (xor x y) c) *
        (sign x * sign y * (a - (bit x - bit y) * b)) =
    if c then a else (bit x - bit y) * b := by
  cases x <;> cases y <;> cases c <;> norm_num [bit, sign, dif, xor]

theorem excess (x y p q : Bool) :
    (dif (xor x p) (xor y q) - dif x y) * sign y = sign x * dif p q := by
  cases x <;> cases y <;> cases p <;> cases q <;> norm_num [sign, dif, bit, xor]

#print axioms telescope
#print axioms shear
#print axioms excess
#print axioms inner
#print axioms extend

end Pooled
