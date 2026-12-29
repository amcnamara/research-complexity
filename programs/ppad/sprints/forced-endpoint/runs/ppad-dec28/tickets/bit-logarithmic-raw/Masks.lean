import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
Transfer the number of successful deterministic words from sparse Boolean
overrides to every mask. No bound on the number of words is used.
-/
namespace Masks
open Finset
open scoped Classical
noncomputable section

variable {X W : Type}

inductive Tree (X : Type)
  | give (v : ℤ)
  | ask (x : X) (yes no : Tree X)

def depth : Tree X → ℕ
  | .give _ => 0
  | .ask _ y n => max (depth y) (depth n) + 1

def eval (s : Finset X) : Tree X → ℤ
  | .give v => v
  | .ask x y n => if x ∈ s then eval s y else eval s n

def diff (s : Finset X) (f : Finset X → ℤ) :=
  ∑ t ∈ s.powerset, (-1 : ℤ)^t.card * f t

theorem split (s : Finset X) (f : Finset X → ℤ) {x : X} (hx : x ∉ s) :
    diff (insert x s) f = diff s f - diff s (fun t => f (insert x t)) := by
  have out : ∀ t ∈ s.powerset, x ∉ t := fun _ ht h => hx (mem_powerset.mp ht h)
  have hd : Disjoint s.powerset (s.powerset.image (insert x)) := by
    apply disjoint_left.mpr
    intro t ht h
    obtain ⟨u, _, rfl⟩ := mem_image.mp h
    exact out _ ht (mem_insert_self _ _)
  have hinj : Set.InjOn (insert x) (s.powerset : Set (Finset X)) := by
    intro a ha b hb h
    have h' := congrArg (fun t : Finset X => t.erase x) h
    simpa only [erase_insert (out _ ha), erase_insert (out _ hb)] using h'
  rw [diff, powerset_insert, sum_union hd, sum_image hinj, sub_eq_add_neg, diff, diff,
    ← sum_neg_distrib]
  congr 1
  apply sum_congr rfl
  intro t ht
  rw [card_insert_of_not_mem (out _ ht), pow_succ]
  ring

theorem vanish (q : Tree X) (s u : Finset X) (large : depth q < s.card) :
    diff s (fun t => eval (u ∪ t) q) = 0 := by
  induction q generalizing s u with
  | give v =>
    obtain ⟨x, hx⟩ := card_pos.mp ((Nat.zero_le _).trans_lt large)
    conv_lhs => lhs; rw [← insert_erase hx]
    rw [split _ _ (not_mem_erase _ _)]
    simp only [eval, sub_self]
  | ask x y n ihy ihn =>
    rw [depth] at large
    by_cases seen : x ∈ u
    · simpa [eval, seen] using ihy s u (by omega)
    by_cases here : x ∈ s
    · conv_lhs => lhs; rw [← insert_erase here]
      rw [split _ _ (not_mem_erase _ _)]
      have card := card_erase_of_mem here
      have l := ihn (s.erase x) u (by omega)
      have r := ihy (s.erase x) (insert x u) (by omega)
      have left : diff (s.erase x) (fun t => eval (u ∪ t) (.ask x y n)) = 0 := by
        rw [← l]
        apply sum_congr rfl
        intro t ht
        have h : x ∉ t := fun a => not_mem_erase x s (mem_powerset.mp ht a)
        simp [eval, seen, h]
      rw [left]
      simpa [eval, union_insert, insert_union] using r
    · rw [← ihn s u (by omega)]
      apply sum_congr rfl
      intro t ht
      have h : x ∉ t := fun a => here (mem_powerset.mp ht a)
      simp [eval, seen, h]

theorem transfer [Fintype W] (q : W → Tree X) {d : ℕ} {k : ℤ}
    (bounded : ∀ w, depth (q w) ≤ d)
    (small : ∀ s : Finset X, s.card ≤ d → ∑ w, eval s (q w) = k)
    (s : Finset X) : ∑ w, eval s (q w) = k := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases h : s.card ≤ d
    · exact small s h
    have single (w : W) : diff s (fun t => eval t (q w)) = 0 := by
      simpa using vanish (q w) s ∅ ((bounded w).trans_lt (lt_of_not_ge h))
    have con : diff s (fun _ => k) = 0 := by
      simpa [eval] using vanish (.give k) s ∅ (by rw [depth]; omega)
    have zero : diff s (fun t => (∑ w, eval t (q w)) - k) = 0 := by
      unfold diff
      simp only [mul_sub, sum_sub_distrib, mul_sum]
      rw [sum_comm, sub_eq_zero]
      exact (sum_eq_zero (fun w _ => single w)).trans con.symm
    unfold diff at zero
    rw [sum_eq_single s] at zero
    · have unit : (-1 : ℤ)^s.card ≠ 0 := pow_ne_zero _ (by decide)
      exact sub_eq_zero.mp ((mul_eq_zero.mp zero).resolve_left unit)
    · intro t ht hts
      simp only [ih t (Finset.ssubset_iff_subset_ne.mpr ⟨mem_powerset.mp ht, hts⟩), sub_self, mul_zero]
    · simp

#print axioms transfer
#print axioms split
#print axioms vanish
end
end Masks
