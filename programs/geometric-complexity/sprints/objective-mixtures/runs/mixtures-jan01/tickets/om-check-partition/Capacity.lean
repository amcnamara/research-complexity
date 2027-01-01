import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Card

/-! Kaibel–Weltge's valid-set count, Theorem 1 (arXiv:1307.3543v6).
Digits 0,1,2 describe unused, row-only, column-only positions. -/
namespace SubsetCapacity
open Finset
abbrev Word (n : ℕ) := Fin n → Fin 3
variable {n : ℕ}

def hits (x y : Word n) : ℕ := ∑ i, if x i = 1 ∧ y i = 2 then 1 else 0

def Valid (R : Finset (Word n)) : Prop := ∀ x ∈ R, ∀ y ∈ R, hits x y ≠ 1

def prepend (a : Fin 3) (x : Word n) : Word (n+1) :=
  Fin.cons (α := fun _ => Fin 3) a x

lemma cross (a b : Fin 3) (x y : Word n) :
    hits (prepend a x) (prepend b y) = (if a = 1 ∧ b = 2 then 1 else 0) + hits x y := by
  unfold hits
  rw [Fin.sum_univ_succ]
  simp [prepend]

lemma self (x : Word n) : hits x x = 0 := by
  refine sum_eq_zero fun i _ => if_neg ?_
  omega

def tails (R : Finset (Word (n+1))) (a : Fin 3) :=
  univ.filter fun x : Word n => prepend a x ∈ R

lemma split_count (R : Finset (Word (n+1))) :
    R.card = (tails R 0).card + (tails R 1).card + (tails R 2).card := by
  let e : (Fin 3 × Word n) ≃ Word (n+1) := Fin.consEquiv (fun _ => Fin 3)
  calc
    _ = ∑ x, if x ∈ R then 1 else 0 := by rw [Fintype.sum_ite_mem]; simp
    _ = ∑ a : Fin 3, (tails R a).card := by
      rw [← Equiv.sum_comp e, Fintype.sum_prod_type]
      exact sum_congr rfl (fun a _ => (card_filter (fun x : Word n => prepend a x ∈ R) univ).symm)
    _ = _ := by simp [Fin.sum_univ_succ, add_assoc]

lemma merge_valid {R : Finset (Word (n+1))} (hv : Valid R) (d : Fin 3) :
    Valid (tails R 0 ∪ tails R d) := by
  have lift_one (x : Word n) (hx : x ∈ tails R 0 ∪ tails R d) :
      ∃ a, (a = 0 ∨ a = d) ∧ prepend a x ∈ R := by
    rcases mem_union.mp hx with h|h
    · exact ⟨0, Or.inl rfl, (mem_filter.mp h).2⟩
    · exact ⟨d, Or.inr rfl, (mem_filter.mp h).2⟩
  intro x hx y hy
  obtain ⟨a, ha, ax⟩ := lift_one x hx
  obtain ⟨b, hb, by'⟩ := lift_one y hy
  have h := hv _ ax _ by'
  have hn : ¬(a = 1 ∧ b = 2) := by omega
  rwa [cross, if_neg hn, zero_add] at h

theorem capacity (R : Finset (Word n)) (hv : Valid R) : R.card ≤ 2^n := by
  induction n with
  | zero => simpa [Word, Fintype.card_fun] using card_le_univ R
  | succ n ih =>
    have ds : Disjoint (tails R 1) (tails R 2) := by
      refine disjoint_left.mpr fun x hx hy => ?_
      have h := hv _ (mem_filter.mp hx).2 _ (mem_filter.mp hy).2
      simp [cross, self] at h
    have small : (tails R 0 ∩ tails R 1).card + (tails R 0 ∩ tails R 2).card ≤
        (tails R 0).card := by
      rw [← card_union_of_disjoint (ds.mono inter_subset_right inter_subset_right)]
      exact card_le_card (union_subset inter_subset_left inter_subset_left)
    have l := ih _ (merge_valid hv 1)
    have r := ih _ (merge_valid hv 2)
    have ll := card_union_add_card_inter (tails R 0) (tails R 1)
    have rr := card_union_add_card_inter (tails R 0) (tails R 2)
    rw [split_count, pow_succ]
    omega

theorem cover_bound {J : Type*} [Fintype J] (R : J → Finset (Word n))
    (hv : ∀ j, Valid (R j)) (hc : ∀ x, ∃ j, x ∈ R j) :
    3^n ≤ Fintype.card J * 2^n := by
  have all : univ.biUnion R = univ :=
    eq_univ_iff_forall.mpr fun x => by
      obtain ⟨j,hj⟩ := hc x
      exact mem_biUnion.mpr ⟨j, mem_univ _, hj⟩
  calc
    3^n = (univ.biUnion R).card := by simp [all, Word, Fintype.card_fun]
    _ ≤ ∑ j, (R j).card := card_biUnion_le
    _ ≤ ∑ _j : J, 2^n := sum_le_sum fun j _ => capacity _ (hv j)
    _ = _ := by simp

#print axioms capacity
#print axioms cover_bound
end SubsetCapacity
