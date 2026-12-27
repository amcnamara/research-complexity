import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Card

/- A singleton occurrence in a tuple has a private set that is absent
   from every other occurrence. Centering kills all coefficients whose
   support misses the set, including with unrestricted shared inputs. -/
namespace LoadPrivate
open Finset

variable {I J : Type} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]

def vary (P : Finset I) (y : ↥P → Bool) (x : I → Bool) : I → Bool :=
  fun i => if h : i ∈ P then xor (x i) (y ⟨i,h⟩) else x i

omit [Fintype I] in
theorem invol (P : Finset I) (y : ↥P → Bool) : Function.Involutive (vary P y) := by
  intro x
  funext i
  by_cases h : i ∈ P
  · cases he : y ⟨i,h⟩ <;> simp [vary, h, he]
  · simp [vary, h]

def char (S : Finset I) (x : I → Bool) : ℝ :=
  ∏ i ∈ S, if x i then (-1 : ℝ) else 1

def coeff (f : J → (I → Bool) → ℝ) (S : Finset I) : ℝ :=
  ∑ x : I → Bool, char S x * ∏ l, f l x

theorem missed (f : J → (I → Bool) → ℝ) (S P : Finset I) (j : J)
    (center : ∀ x, (∑ y : ↥P → Bool, f j (vary P y x)) = 0)
    (priv : ∀ l, l ≠ j → ∀ x y, f l (vary P y x) = f l x)
    (miss : ∀ i ∈ S, i ∉ P) : coeff f S = 0 := by
  classical
  let F : (I → Bool) → ℝ := fun x => char S x * ∏ l, f l x
  have per (x : I → Bool) : (∑ y : ↥P → Bool, F (vary P y x)) = 0 := by
    let a := char S x * ∏ l ∈ univ.erase j, f l x
    have separate (y : ↥P → Bool) : F (vary P y x) = a * f j (vary P y x) := by
      have ch : char S (vary P y x) = char S x := by
        apply prod_congr rfl
        intro i hi
        simp [vary, miss i hi]
      have oth : (∏ l ∈ univ.erase j, f l (vary P y x)) =
          ∏ l ∈ univ.erase j, f l x := by
        apply prod_congr rfl
        intro l hl
        exact priv l (mem_erase.mp hl).1 x y
      unfold F a
      rw [ch, ← Finset.prod_erase_mul _ _ (mem_univ j), oth, mul_assoc]
    simp_rw [separate]
    rw [← Finset.mul_sum, center, mul_zero]
  have total : (Fintype.card (↥P → Bool) : ℝ) * coeff f S = 0 := by
    calc
      _ = ∑ _y : ↥P → Bool, coeff f S := by simp
      _ = ∑ y : ↥P → Bool, ∑ x : I → Bool, F (vary P y x) := by
        apply sum_congr rfl
        intro y _
        exact (Equiv.sum_comp (show (I → Bool) ≃ (I → Bool) from
          ⟨vary P y, vary P y, invol P y, invol P y⟩) F).symm
      _ = 0 := by rw [Finset.sum_comm]; simp [per]
  exact (mul_eq_zero.mp total).resolve_left (by exact_mod_cast Fintype.card_ne_zero)

theorem large_support (f : J → (I → Bool) → ℝ) (S : Finset I)
    (single : Finset J) (P : J → Finset I)
    (center : ∀ j ∈ single, ∀ x, (∑ y : ↥(P j) → Bool, f j (vary (P j) y x)) = 0)
    (priv : ∀ j ∈ single, ∀ l, l ≠ j → ∀ x y, f l (vary (P j) y x) = f l x)
    (disjoint : ∀ j ∈ single, ∀ l ∈ single, ∀ i ∈ P j, i ∈ P l → j = l)
    (nz : coeff f S ≠ 0) : single.card ≤ S.card := by
  classical
  have hits : ∀ j ∈ single, ∃ i ∈ S, i ∈ P j := by
    intro j hj
    by_contra! miss
    exact nz (missed f S (P j) j (center j hj) (priv j hj) miss)
  choose i hi hiP using hits
  let pick : ↥single → ↥S := fun j => ⟨i j j.property, hi j j.property⟩
  have inj : Function.Injective pick := by
    intro j l he
    have eq : i j j.property = i l l.property := congrArg Subtype.val he
    exact Subtype.ext (disjoint j j.property l l.property _ (hiP _ j.property)
      (by rw [eq]; exact hiP _ l.property))
  simpa only [Fintype.card_coe] using Fintype.card_le_of_injective pick inj

#print axioms invol
#print axioms missed
#print axioms large_support
end LoadPrivate
