import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

namespace PrefixDensity
open Finset

variable {α β γ : Type}

/-- The representatives need not use the same subset of low addresses.
    Charge every bit already present to a previous name. -/
theorem distinct [DecidableEq γ] (names : Finset α) (bits : α → Finset γ)
    (K r d : ℕ) (bound : names.card ≤ K)
    (enough : ∀ i ∈ names, r ≤ (bits i).card)
    (overlap : ∀ i ∈ names, ∀ j ∈ names, i ≠ j → (bits i ∩ bits j).card ≤ d) :
    names.card * (r - K*d) ≤ (names.biUnion bits).card := by
  classical
  induction names using Finset.induction_on with
  | empty => simp
  | @insert x s fresh ih =>
    rw [card_insert_of_not_mem fresh] at bound ⊢
    have sub : s ⊆ insert x s := subset_insert _ _
    have prev := ih (by omega) (fun i hi => enough i (sub hi))
      (fun i hi j hj => overlap i (sub hi) j (sub hj))
    have ex := enough x (mem_insert_self _ _)
    have loss : (bits x ∩ s.biUnion bits).card ≤ K*d := by
      apply le_trans _ (Nat.mul_le_mul_right d (show s.card ≤ K by omega))
      apply le_trans _ (card_biUnion_le_card_mul s (fun j => bits x ∩ bits j) d
        (fun j hj => overlap x (mem_insert_self _ _) j (sub hj)
          (by intro eq; exact fresh (eq.symm ▸ hj))))
      apply card_le_card
      intro v hv
      obtain ⟨hx, hs⟩ := mem_inter.mp hv
      obtain ⟨j, hj, hvj⟩ := mem_biUnion.mp hs
      exact mem_biUnion.mpr ⟨j, hj, mem_inter.mpr ⟨hx, hvj⟩⟩
    have := card_union_add_card_inter (bits x) (s.biUnion bits)
    have keep := card_le_card (subset_union_right (s₁ := bits x) (s₂ := s.biUnion bits))
    rw [Nat.succ_mul, biUnion_insert]
    omega

/-- A chosen diameter below W stays together for at least W minus diameter
    translates. Number sites from a common lower bound on this trajectory. -/
theorem translates (W lo diameter : ℕ) (pos : 0 < W) :
    W - diameter ≤ ((range W).filter
      (fun s => (lo + s) % W + diameter < W)).card := by
  let shift := fun i => (W - lo % W + i) % W
  have residue (i : ℕ) (hi : i ∈ range (W-diameter)) : (lo + shift i) % W = i := by
    have step : lo % W + (W - lo % W + i) = W + i := by
      have := Nat.mod_lt lo pos
      omega
    have small : i < W := by have := mem_range.mp hi; omega
    unfold shift
    rw [Nat.add_mod lo, Nat.mod_mod, Nat.add_mod_mod, step,
      Nat.add_mod_left, Nat.mod_eq_of_lt small]
  rw [← card_range (W-diameter)]
  apply card_le_card_of_injOn shift
  · intro i hi
    exact mem_filter.mpr ⟨mem_range.mpr (Nat.mod_lt _ pos), by
      rw [residue i hi]; have := mem_range.mp hi; omega⟩
  · intro i hi j hj same
    rw [← residue i hi, ← residue j hj, show shift i = shift j from same]

/-- Sum over a set of names only once, choosing an arbitrary physical copy
    for each name. The translated count uses a union over copies. -/
theorem oneEach (names : Finset α) (lo span : α → β → ℕ) (takeCopy : α → β)
    (W : ℕ) (pos : 0 < W) (counted : ℕ → α → Prop)
    [∀ s, DecidablePred (counted s)]
    (covers : ∀ s ∈ range W, ∀ i ∈ names, ∀ j,
       (lo i j + s) % W + span i j < W → counted s i) :
    (∑ i ∈ names, (W - span i (takeCopy i))) ≤
    ∑ s ∈ range W, (names.filter (counted s)).card := by
  calc
    _ ≤ ∑ i ∈ names, ((range W).filter (fun s => counted s i)).card := by
      apply sum_le_sum
      intro i hi
      refine (translates W (lo i (takeCopy i)) (span i (takeCopy i)) pos).trans ?_
      apply card_le_card
      intro s hs
      obtain ⟨h1,h2⟩ := mem_filter.mp hs
      exact mem_filter.mpr ⟨h1,covers s h1 i hi _ h2⟩
    _ = _ := by
      have repr {ι : Type} (s : Finset ι) (p : ι → Prop) [DecidablePred p] :
          (s.filter p).card = ∑ x ∈ s, if p x then 1 else 0 := by simp
      simp only [repr]
      rw [sum_comm]

/-- All physical copies pay their own span. Repeat the same translated count
    of distinct names on the right, never a product of their seed probabilities. -/
theorem allCopies (names : Finset α) (copies : Finset β)
    (lo span : α → β → ℕ) (W : ℕ) (pos : 0 < W) (counted : ℕ → α → Prop)
    [∀ s, DecidablePred (counted s)]
    (covers : ∀ s ∈ range W, ∀ i ∈ names, ∀ j,
       (lo i j + s) % W + span i j < W → counted s i) :
    copies.card * (names.card * W) ≤ (∑ j ∈ copies, ∑ i ∈ names, span i j) +
      copies.card * ∑ s ∈ range W, (names.filter (counted s)).card := by
  let F := ∑ s ∈ range W, (names.filter (counted s)).card
  have per (j : β) : names.card * W ≤ (∑ i ∈ names, span i j) + F := by
    have h := oneEach names lo span (fun _ => j) W pos counted covers
    have z : (∑ _i ∈ names, W) ≤ ∑ i ∈ names, (span i j + (W - span i j)) :=
      sum_le_sum (fun i _ => by omega)
    rw [sum_add_distrib] at z
    simpa using z.trans (Nat.add_le_add_left h _)
  have z := sum_le_sum (s := copies) (fun j _ => per j)
  rw [sum_add_distrib] at z
  simpa using z

#print axioms distinct
#print axioms translates
#print axioms oneEach
#print axioms allCopies
end PrefixDensity
