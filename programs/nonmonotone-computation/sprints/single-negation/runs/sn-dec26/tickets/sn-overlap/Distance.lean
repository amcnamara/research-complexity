import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Pi

/-!
Alternative proof of the distance graph independence bound.
Use only projections of size p-1. Over the prime field their incidence
vectors have identity Gram matrix by the first digit of Lucas's theorem.
-/
namespace SupportOverlap.Distance
open Finset

variable {p : ℕ} [Fact p.Prime]

theorem residue (a : ℕ) (amax : a ≤ 2*p-1) :
    (a.choose (p-1) : ZMod p) =
      if a = p-1 ∨ a = 2*p-1 then 1 else 0 := by
  have hp := (Fact.out : p.Prime).one_lt
  have d := Choose.choose_modEq_choose_mod_mul_choose_div_nat
    (p := p) (n := a) (k := p-1)
  rw [Nat.mod_eq_of_lt (show p-1 < p by omega),
    Nat.div_eq_of_lt (show p-1 < p by omega), Nat.choose_zero_right, mul_one] at d
  rw [(ZMod.natCast_eq_natCast_iff _ _ _).mpr d]
  have low : a % p = if a < p then a else a-p := by
    by_cases h : a < p
    · rw [if_pos h, Nat.mod_eq_of_lt h]
    · rw [if_neg h, Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
  split_ifs with h
  · have : a % p = p-1 := by split_ifs at low <;> omega
    simp [this]
  · have : a % p < p-1 := by split_ifs at low <;> omega
    simp [Nat.choose_eq_zero_of_lt this]

variable {I A X : Type} [Fintype I] [Fintype A] [Fintype X]
  [DecidableEq I] [DecidableEq A] [DecidableEq X]

def parts (I : Type) [Fintype I] (p : ℕ) : Finset (Finset I) :=
  univ.powersetCard (p-1)

def restrictTo (s : Finset I) (w : I → A) : (↥s → A) := fun i => w i

def agreements (x y : I → A) := univ.filter fun i => x i = y i

omit [Fintype A] [Fintype X] [DecidableEq X] [Fact p.Prime] in
theorem agreement_sum (x y : I → A) :
    (∑ s : ↥(parts I p), if restrictTo s.val x = restrictTo s.val y
      then (1 : ZMod p) else 0) =
      ((agreements x y).card.choose (p-1) : ZMod p) := by
  classical
  let f (s : Finset I) := if s ⊆ agreements x y then (1 : ZMod p) else 0
  have eq : ∀ s : Finset I, restrictTo s x = restrictTo s y ↔ s ⊆ agreements x y := by
    intro s
    constructor
    · intro h i hi
      exact mem_filter.mpr ⟨mem_univ _, congrFun h ⟨i, hi⟩⟩
    · intro h
      funext i
      exact (mem_filter.mp (h i.property)).2
  have filterEq : (parts I p).filter (fun s => s ⊆ agreements x y) =
      (agreements x y).powersetCard (p-1) := by
    ext s
    simp [parts, mem_powersetCard, and_comm]
  calc
    _ = ∑ s : ↥(parts I p), f s.val := by
      apply Fintype.sum_congr
      intro s
      simp only [f, eq]
    _ = ∑ s ∈ parts I p, f s := sum_coe_sort _ _
    _ = _ := by
      unfold f
      rw [sum_boole, filterEq, card_powersetCard]

/-- No two distinct words agree in p-1 positions (distance p).
The explicit encoding is decoded by sums of matching projections. -/
theorem forbidden (w : X → I → A) (inj : Function.Injective w)
    (size : Fintype.card I = 2*p-1)
    (avoid : ∀ x y, x ≠ y → (agreements (w x) (w y)).card ≠ p-1) :
    Fintype.card X ≤ (2*p-1).choose (p-1) * Fintype.card A ^ (p-1) := by
  classical
  have hp := (Fact.out : p.Prime).one_lt
  have gram (x y : X) :
      (∑ s : ↥(parts I p), if restrictTo s.val (w x) = restrictTo s.val (w y)
        then (1 : ZMod p) else 0) = if x = y then 1 else 0 := by
    have bound : (agreements (w x) (w y)).card ≤ 2*p-1 := by
      rw [← size]
      exact card_le_univ _
    rw [agreement_sum, residue _ bound]
    by_cases h : x = y
    · subst y
      simp [agreements, size]
    · have ne : (agreements (w x) (w y)).card ≠ 2*p-1 := by
        intro eq
        have all : agreements (w x) (w y) = univ :=
          eq_of_subset_of_card_le (subset_univ _) (by rw [card_univ, size, eq])
        apply h
        apply inj
        funext i
        have mem : i ∈ agreements (w x) (w y) := all.symm ▸ mem_univ _
        exact (mem_filter.mp mem).2
      simp [h, avoid x y h, ne]
  let T := (s : ↥(parts I p)) → (↥s.val → A) → ZMod p
  let enc (c : X → ZMod p) : T := fun s a =>
    ∑ x, (if restrictTo s.val (w x) = a then (1 : ZMod p) else 0) * c x
  let dec (b : T) (y : X) := ∑ s, b s (restrictTo s.val (w y))
  have left : Function.LeftInverse dec enc := by
    intro c
    funext y
    dsimp only [dec, enc]
    rw [sum_comm]
    simp_rw [← sum_mul, gram]
    simp
  have bound := Fintype.card_le_of_injective enc left.injective
  have sizes (s : ↥(parts I p)) : Fintype.card (↥s.val) = p-1 := by
    rw [Fintype.card_coe]
    exact (mem_powersetCard.mp s.property).2
  unfold T at bound
  rw [Fintype.card_fun, Fintype.card_pi] at bound
  simp only [Fintype.card_fun, sizes, ZMod.card, prod_const, card_univ,
    Fintype.card_coe, parts, card_powersetCard, size, ← pow_mul] at bound
  rw [mul_comm]
  exact (Nat.pow_le_pow_iff_right hp).mp bound

#print axioms residue
#print axioms agreement_sum
#print axioms forbidden
end SupportOverlap.Distance
