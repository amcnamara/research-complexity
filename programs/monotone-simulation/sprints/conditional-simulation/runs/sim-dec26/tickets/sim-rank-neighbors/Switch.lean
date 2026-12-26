import Mathlib.Data.Finset.Card

/- A pair away from the deletion may inspect the degrees of all its
common neighbors. Construct another graph above the old graph that
agrees with the new one on both inspected rows and all vertex degrees. -/
namespace CommonSwitch
open Finset

variable {V : Type} [DecidableEq V]
abbrev Rows (V : Type) := V → Finset V

def Simple (Y : Rows V) : Prop :=
  (∀ i, i ∉ Y i) ∧ (∀ i j, j ∈ Y i ↔ i ∈ Y j)

def edge (a b i j : V) : Prop := (i = a ∧ j = b) ∨ (i = b ∧ j = a)

def exchange (s : Finset V) (p q : V) : Finset V := insert q (s.erase p)

theorem exchange_size {s : Finset V} {p q : V} (hp : p ∈ s) (hq : q ∉ s) :
    (exchange s p q).card = s.card := by
  have hq' : q ∉ s.erase p := fun h => hq (mem_of_mem_erase h)
  rw [exchange, card_insert_of_not_mem hq', card_erase_add_one hp]

def switched (Y : Rows V) (a b p q i : V) : Finset V :=
  if i = a then exchange (Y i) p b
  else if i = b then exchange (Y i) q a
  else if i = p then exchange (Y i) a q
  else if i = q then exchange (Y i) b p
  else Y i

theorem switch_mem (Y : Rows V) (a b p q i j : V)
    (ab : a ≠ b) (ap : a ≠ p) (aq : a ≠ q) (bp : b ≠ p) (bq : b ≠ q) (pq : p ≠ q) :
    j ∈ switched Y a b p q i ↔ edge a b i j ∨ edge p q i j ∨
      (j ∈ Y i ∧ ¬edge a p i j ∧ ¬edge b q i j) := by
  simp only [switched, exchange, edge]
  split_ifs <;> subst_vars <;> simp [*, Ne.symm ab, Ne.symm ap, Ne.symm aq, Ne.symm bp, Ne.symm bq, Ne.symm pq] <;> tauto

theorem reroute (X Y : Rows V) (a b p q : V)
    (ab : a ≠ b) (ap : a ≠ p) (aq : a ≠ q) (bp : b ≠ p) (bq : b ≠ q) (pq : p ≠ q)
    (simple : Simple Y) (missing : b ∉ Y a) (unused : q ∉ Y p)
    (first : p ∈ Y a) (second : q ∈ Y b)
    (old : ∀ i j, j ∈ X i → edge a b i j ∨
        (j ∈ Y i ∧ ¬edge a p i j ∧ ¬edge b q i j)) :
    ∃ Z : Rows V, Simple Z ∧ (∀ i, X i ⊆ Z i) ∧
      (∀ i, (Z i).card = (Y i).card) ∧
      (∀ i, i ≠ a → i ≠ b → i ≠ p → i ≠ q → Z i = Y i) := by
  have spec := fun i j => switch_mem Y a b p q i j ab ap aq bp bq pq
  obtain ⟨irr, sym⟩ := simple
  refine ⟨switched Y a b p q, ⟨?_, ?_⟩, ?_, ?_, ?_⟩
  · intro i
    rw [spec]
    specialize irr i
    unfold edge
    rintro ((⟨rfl,rfl⟩ | ⟨rfl,rfl⟩) | (⟨rfl,rfl⟩ | ⟨rfl,rfl⟩) | ⟨h,_⟩) <;> contradiction
  · intro i j
    rw [spec, spec j i, sym i j]
    unfold edge
    simp only [and_comm, or_comm]
  · intro i j hij
    rw [spec]
    exact (old i j hij).imp_right Or.inr
  · intro i
    unfold switched
    split_ifs with h k l m
    · subst i
      exact exchange_size first missing
    · subst i
      exact exchange_size second (mt (sym b a).mp missing)
    · subst i
      exact exchange_size ((sym a p).mp first) unused
    · subst i
      exact exchange_size ((sym b q).mp second) (mt (sym q p).mp unused)
    · rfl
  · intro i ha hb hp hq
    simp only [switched, if_neg ha, if_neg hb, if_neg hp, if_neg hq]

omit [DecidableEq V] in /-- The observation can even use every degree at its original label in
this disjoint comparison. The score is restricted to simple graphs. -/
theorem disjoint_value {W : Type} [Preorder W] (X Y Z : Rows V) (i j : V) (f : Rows V → W)
    (increasing : ∀ A B, Simple A → Simple B → (∀ u, A u ⊆ B u) → f A ≤ f B)
    (locality : ∀ A B, A i = B i → A j = B j →
      (∀ u, (A u).card = (B u).card) → f A = f B)
    (hx : Simple X) (hz : Simple Z) (super : ∀ u, X u ⊆ Z u)
    (sizes : ∀ u, (Z u).card = (Y u).card)
    (rowi : Z i = Y i) (rowj : Z j = Y j) : f X ≤ f Y := by
  rw [← locality Z Y rowi rowj sizes]
  exact increasing X Z hx hz super

#print axioms exchange_size
#print axioms switch_mem
#print axioms reroute
#print axioms disjoint_value
end CommonSwitch
