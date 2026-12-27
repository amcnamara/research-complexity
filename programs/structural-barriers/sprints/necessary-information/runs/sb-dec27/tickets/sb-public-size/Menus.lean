import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Converting a union of cylinders into a maximum over messages.
Each of the t blocks casts b identical votes. Extra slots cast zero.
The baseline message collects b(t-1) votes independently of the tuple. -/

noncomputable section
open Finset
open scoped Classical
namespace Menus

variable {T M U X : Type} [Fintype T] [Fintype M]

def count (passes : T → M → Prop) (m : M) : ℕ :=
  (univ.filter (fun i => passes i m)).card

def score (b : ℕ) (passes : T → M → Prop) : ℕ :=
  max (b * (Fintype.card T - 1)) (univ.sup (fun m => b * count passes m))

theorem maximum [Nonempty T] (b : ℕ) (passes : T → M → Prop) :
    score b passes = b * (Fintype.card T - 1) +
      (if ∃ m, ∀ i, passes i m then b else 0) := by
  unfold score
  split
  next h =>
    obtain ⟨m, hm⟩ := h
    have hc : count passes m = Fintype.card T := by simp [count, hm]
    have ht : 0 < Fintype.card T := Fintype.card_pos
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel ht]
    apply le_antisymm
    · refine max_le (Nat.mul_le_mul_left _ (Nat.sub_le _ _)) ?_
      exact Finset.sup_le_iff.mpr fun m' _ => Nat.mul_le_mul_left _ (card_le_univ _)
    · exact le_max_of_le_right (Finset.le_sup_of_le (mem_univ m)
        (Nat.mul_le_mul_left b hc.ge))
  next h =>
    rw [Nat.add_zero]
    apply max_eq_left
    refine Finset.sup_le_iff.mpr fun m _ => Nat.mul_le_mul_left b ?_
    have hne : (univ.filter (fun i => passes i m)) ≠ univ := by
      intro eq
      apply h
      refine ⟨m, fun i => ?_⟩
      have hi : i ∈ univ.filter (fun i => passes i m) := by rw [eq]; exact mem_univ i
      exact (mem_filter.mp hi).2
    have lt := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨filter_subset _ _, hne⟩)
    rw [card_univ] at lt
    exact Nat.le_sub_one_of_lt lt

/-- If a local verification ignores its block, each individual voter
from that block can compute it from the tuple with that voter removed. -/
theorem localVote (B : Set U) (u : U) (hu : u ∈ B)
    (v : (U → X) → Bool)
    (blind : ∀ x y, (∀ i, i ∉ B → x i = y i) → v x = v y) (fallback : X) :
    ∃ f : ({i : U // i ≠ u} → X) → Bool, ∀ x, v x = f (fun i => x i.val) := by
  let extend (z : {i : U // i ≠ u} → X) (i : U) :=
    if h : i ≠ u then z ⟨i, h⟩ else fallback
  refine ⟨fun z => v (extend z), fun x => blind x _ ?_⟩
  intro i hi
  have h : i ≠ u := fun eq => hi (eq.symm ▸ hu)
  simp [extend, h]

#print axioms maximum
#print axioms localVote
end Menus
