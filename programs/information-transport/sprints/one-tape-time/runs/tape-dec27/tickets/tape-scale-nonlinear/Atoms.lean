import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-!
A comparison of two arbitrary finite input laws. Uniformity of the tuple
of output bits is not assumed on either side. The second input law can,
for instance, be uniform on raw tails, followed by a nonlinear map.
-/

namespace PolynomialAtoms

open Finset

variable {I A B : Type*} [Fintype I] [DecidableEq I]

def sign (s : Finset I) (x y : I → Bool) : ℝ :=
  ∏ i ∈ s, if x i = y i then (1 : ℝ) else -1

omit [DecidableEq I] in
theorem inversion (x y : I → Bool) :
    ∑ s ∈ (univ : Finset I).powerset, sign s x y =
      if x = y then (2 : ℝ) ^ Fintype.card I else 0 := by
  unfold sign
  rw [← prod_one_add]
  by_cases h : x = y
  · subst x
    simp [show (1 : ℝ) + 1 = 2 by ring]
  · rw [if_neg h]
    obtain ⟨i, hi⟩ := Function.ne_iff.mp h
    apply prod_eq_zero (mem_univ i)
    simp [hi]

variable [Fintype A] [Fintype B]

def coeff (p : A → ℝ) (f : A → I → Bool) (y : I → Bool) (s : Finset I) : ℝ :=
  ∑ a, p a * sign s (f a) y

def mass (p : A → ℝ) (f : A → I → Bool) (y : I → Bool) : ℝ :=
  ∑ a, if f a = y then p a else 0

omit [DecidableEq I] in
theorem expand (p : A → ℝ) (f : A → I → Bool) (y : I → Bool) :
    ∑ s ∈ (univ : Finset I).powerset, coeff p f y s =
      (2 : ℝ) ^ Fintype.card I * mass p f y := by
  unfold coeff mass
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun a _ => ?_
  rw [← mul_sum, inversion]
  split <;> ring

/-- An error on each nonempty sign costs less than one such error on
a single atom. The statement is scaled to keep all factors exact. -/
theorem compare_atom (p : A → ℝ) (q : B → ℝ) (f : A → I → Bool)
    (g : B → I → Bool) (y : I → Bool) (ε : ℝ)
    (total : ∑ a, p a = ∑ b, q b)
    (close : ∀ s : Finset I, s ≠ ∅ → |coeff p f y s - coeff q g y s| ≤ ε) :
    (2 : ℝ) ^ Fintype.card I * |mass p f y - mass q g y| ≤
      ↑(2 ^ Fintype.card I - 1 : ℕ) * ε := by
  let masks := (univ : Finset I).powerset
  let err := fun s => coeff p f y s - coeff q g y s
  have zero : err ∅ = 0 := by simp [err, coeff, sign, total]
  have he : ∅ ∈ masks := by simp [masks]
  have same : (2 : ℝ) ^ Fintype.card I * (mass p f y - mass q g y) =
      ∑ s ∈ masks.erase ∅, err s := by
    rw [mul_sub, ← expand, ← expand, ← sum_sub_distrib]
    change (∑ s ∈ masks, err s) = _
    rw [← sum_erase_add _ err he, zero, add_zero]
  have habs : |(2 : ℝ) ^ Fintype.card I| = (2 : ℝ) ^ Fintype.card I := by
    exact abs_of_nonneg (pow_nonneg zero_le_two _)
  have hb := sum_le_card_nsmul (masks.erase ∅) (fun s => |err s|) ε
    (fun s hs => close s (mem_erase.mp hs).1)
  have hf := (abs_sum_le_sum_abs err (masks.erase ∅)).trans hb
  rw [← same, abs_mul, habs, nsmul_eq_mul, card_erase_of_mem he] at hf
  simpa only [masks, card_powerset, card_univ] using hf

#print axioms inversion
#print axioms expand
#print axioms compare_atom

end PolynomialAtoms
