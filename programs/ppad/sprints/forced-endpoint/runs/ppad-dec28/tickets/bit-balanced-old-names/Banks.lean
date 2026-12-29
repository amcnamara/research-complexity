import Mathlib.Data.Finset.Basic

namespace SeparatedBanks

open Finset

-- The two incoming reads to a removed sink lead to two smaller trees.
-- A copied row reaches the sink exactly if it reaches the attachment in its tree.
def addSink (z t : ℕ) (s : Finset ℕ) := if t ∈ s then insert z s else s

inductive Tree : Finset ℕ → (Finset ℕ → Prop) → Prop
  | single (v : ℕ) : Tree {v} (fun s => s = {v})
  | join {a b : Finset ℕ} {p q : Finset ℕ → Prop}
      (z i j : ℕ) (sep : Disjoint a b)
      (l : Tree a p) (r : Tree b q) :
      Tree (insert z (a ∪ b))
        (fun s => (∃ d, p d ∧ s = addSink z i d) ∨
                  (∃ d, q d ∧ s = addSink z j d))

variable (mate : ℕ → ℕ) (rev : Function.Involutive mate)

def clear (s : Finset ℕ) := ∀ x ∈ s, mate x ∈ s → mate x = x

include rev in
theorem extend {z i : ℕ} {s : Finset ℕ}
    (h : clear mate s) (m : mate z ∉ s) : clear mate (addSink z i s) := by
  unfold addSink
  split
  · intro x hx hy
    rcases mem_insert.mp hx with rfl | a
    · exact (mem_insert.mp hy).resolve_right m
    rcases mem_insert.mp hy with e | b
    · have hx' : mate z = x := by rw [← e, rev x]
      exact False.elim (m (hx'.symm ▸ a))
    exact h _ a b
  · exact h

include rev in
theorem survivor {a : Finset ℕ} {p : Finset ℕ → Prop} (t : Tree a p) :
    ∃ s, p s ∧ s ⊆ a ∧ clear mate s := by
  induction t with
  | single v =>
    refine ⟨{v},rfl,Subset.rfl,?_⟩
    intro x hx h
    rw [mem_singleton.mp hx] at h ⊢
    exact mem_singleton.mp h
  | @join a b p q z i j sep _ _ left right =>
    obtain ⟨s,ps,sa,cs⟩ := left
    obtain ⟨d,qd,db,cd⟩ := right
    by_cases m : mate z ∈ a
    · have h : mate z ∉ d := fun md => disjoint_left.mp sep m (db md)
      refine ⟨addSink z j d,Or.inr ⟨d,qd,rfl⟩,?_,extend mate rev cd h⟩
      have sub : d ⊆ a ∪ b := db.trans subset_union_right
      unfold addSink
      split
      · exact Finset.insert_subset_insert z sub
      · exact sub.trans (subset_insert _ _)
    · refine ⟨addSink z i s,Or.inl ⟨s,ps,rfl⟩,?_,extend mate rev cs (fun ms => m (sa ms))⟩
      have sub : s ⊆ a ∪ b := sa.trans subset_union_left
      unfold addSink
      split
      · exact Finset.insert_subset_insert z sub
      · exact sub.trans (subset_insert _ _)

theorem component {copies extra edges : ℕ} (connected : copies+extra ≤ edges+1)
    (arity : edges ≤ 2*extra) (tight : extra < copies) :
    copies = extra+1 ∧ edges = 2*extra := by omega

theorem budget {n m e d c u b losses missing : ℕ}
    (rows : n+missing = 2*m+d+e) (few : 2*missing ≤ b)
    (inside : c+u ≤ 2*u+2*b)
    (lost : losses+u ≤ missing+d+c+e+2*b)
    (small : n+10*b ≤ 3*m) : losses+5*b ≤ m := by omega

-- The lower and upper reciprocal ports have opposite signs.
theorem reciprocal (x y req : Bool) :
    (x = (req && !y) ∧ y = (x && !false)) ↔
    (req = false ∧ x = false ∧ y = false) := by
  cases x <;> cases y <;> cases req <;> decide

#print axioms extend
#print axioms survivor
#print axioms component
#print axioms budget
#print axioms reciprocal
end SeparatedBanks
