import Mathlib.Data.Finset.SymmDiff
import Mathlib.Data.Finset.BooleanAlgebra
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Push

/- An integer counting proof of the common row bound in signs.md. -/
namespace SignDensity
open Finset
open scoped symmDiff
variable {C P : Type} [Fintype C] [DecidableEq C] [Fintype P] [DecidableEq P]

abbrev Row (P C : Type) := (P → Finset C) × (P → Finset C)
def val (w : Row P C) (i : P × P) := w.1 i.1 ∆ w.2 i.2
def cost (z : Finset C) : ℕ := 3^z.card + 3^zᶜ.card
def total (w : Row P C) : ℕ := ∑ i, cost (val w i)
def good (r : ℕ) (w : Row P C) : Prop :=
  ∀ i, r < (val w i).card ∧ (val w i).card < 3*r

theorem binomial :
    (∑ z : Finset C, cost z) = 2 * 4^(Fintype.card C) := by
  have sum : (∑ z : Finset C, 3^z.card : ℕ) = 4^(Fintype.card C) := by
    simpa using (prod_one_add (f := fun _ : C => (3 : ℕ)) univ).symm
  let perm : Equiv.Perm (Finset C) := Function.Involutive.toPerm (·ᶜ) compl_compl
  unfold cost
  have e : (∑ z : Finset C, 3^zᶜ.card : ℕ) = ∑ z : Finset C, 3^z.card :=
    Equiv.sum_comp perm (fun z => (3 : ℕ)^z.card)
  rw [sum_add_distrib, e, sum, two_mul]

def slide (z : Finset C) (w : Row P C) : Row P C :=
  (fun p => w.1 p ∆ z, w.2)

theorem balance (i : P × P) :
    Fintype.card (Finset C) * (∑ w : Row P C, cost (val w i)) =
    Fintype.card (Row P C) * (2 * 4^(Fintype.card C)) := by
  have inv (z : Finset C) : Function.Involutive (slide (P := P) z) := by
    intro w
    simp [slide]
  calc
    _ = ∑ z : Finset C, ∑ w : Row P C, cost (val (slide z w) i) := by
      have claim (z : Finset C) : (∑ w : Row P C, cost (val (slide z w) i)) =
          ∑ w : Row P C, cost (val w i) :=
        Equiv.sum_comp ((inv z).toPerm _) (fun w => cost (val w i))
      simp [claim]
    _ = ∑ w : Row P C, ∑ z : Finset C, cost (val w i ∆ z) := by
      rw [Finset.sum_comm]
      apply sum_congr rfl
      intro w _
      apply sum_congr rfl
      intro z _
      exact congrArg cost (symmDiff_right_comm _ _ _)
    _ = _ := by
      have claim (w : Row P C) : (∑ z : Finset C, cost (val w i ∆ z)) = 2*4^(Fintype.card C) :=
        (Equiv.sum_comp ((symmDiff_right_involutive (val w i)).toPerm _) cost).trans binomial
      simp [claim]

omit [DecidableEq P] in
theorem fails {r : ℕ} (hc : Fintype.card C = 4*r) (w : Row P C)
    (bad : ¬ good r w) : 27^r ≤ total w := by
  unfold good at bad
  push_neg at bad
  obtain ⟨i, hi⟩ := bad
  have bound : 27^r ≤ cost (val w i) := by
    rw [show 27 = 3^3 by decide, ← pow_mul]
    unfold cost
    by_cases h : r < (val w i).card
    · exact (Nat.pow_le_pow_right (by decide : 0 < 3) (hi h)).trans (Nat.le_add_right _ _)
    · have g : 3*r ≤ (val w i)ᶜ.card := by rw [Finset.card_compl, hc]; omega
      exact (Nat.pow_le_pow_right (by decide : 0 < 3) g).trans (Nat.le_add_left _ _)
  exact bound.trans (single_le_sum (f := fun i => cost (val w i))
    (fun _ _ => Nat.zero_le _) (mem_univ i))

open Classical in
theorem half {r : ℕ} (hc : Fintype.card C = 4*r)
    (room : 4 * (Fintype.card P)^2 * 16^r ≤ 27^r) :
    Fintype.card (Row P C) ≤ 2 * (univ.filter (good (C := C) (P := P) r)).card := by
  classical
  let ok : Finset (Row P C) := univ.filter (good r)
  have count : okᶜ.card * 27^r ≤ ∑ w : Row P C, total w := by
    calc
      _ = ∑ _w ∈ okᶜ, 27^r := by simp
      _ ≤ ∑ w ∈ okᶜ, total w := by
        apply sum_le_sum
        intro w hw
        exact fails hc w (by simpa [ok] using hw)
      _ ≤ _ := sum_le_univ_sum_of_nonneg (fun _ => Nat.zero_le _)
  have scale : Fintype.card (Finset C) * (∑ w : Row P C, total w) =
      (Fintype.card P)^2 * (Fintype.card (Row P C) * (2 * 4^(4*r))) := by
    unfold total
    rw [Finset.sum_comm, mul_sum]
    simp_rw [balance]
    simp [hc, pow_two, mul_assoc]
  have lower : 2 * (∑ w : Row P C, total w) ≤ Fintype.card (Row P C) * 27^r := by
    apply Nat.le_of_mul_le_mul_left _ (show 0 < Fintype.card (Finset C) from Fintype.card_pos)
    rw [mul_left_comm, scale]
    simp only [Fintype.card_finset, hc, pow_mul]
    calc
      _ = (2^4)^r * (Fintype.card (Row P C) * (4 * (Fintype.card P)^2 * 16^r)) := by
        rw [show (4:ℕ)^4 = 2^4 * 16 by decide, mul_pow]
        ring
      _ ≤ _ := by gcongr
  have h : okᶜ.card * 2 ≤ Fintype.card (Row P C) := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 27^r by positivity)
    rw [mul_comm okᶜ.card, mul_assoc]
    exact (Nat.mul_le_mul_left _ count).trans lower
  rw [card_compl] at h
  change _ ≤ 2*ok.card
  omega


theorem room (n b : ℕ) (fit : 2*n ≤ 2^b) :
    4*n^2 * 16^(8*b) ≤ 27^(8*b) := by
  calc
    _ = (2*n)^2 * 16^(8*b) := by ring
    _ ≤ (2^b)^2 * 16^(8*b) := by gcongr
    _ = (2^2 * 16^8)^b := by rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm b 2, pow_mul 16]
    _ ≤ (27^8)^b := Nat.pow_le_pow_left (by decide) b
    _ = _ := (pow_mul _ _ _).symm

#print axioms room

#print axioms balance
#print axioms half
end SignDensity
