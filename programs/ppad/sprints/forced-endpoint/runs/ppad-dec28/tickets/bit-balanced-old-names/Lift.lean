import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Union

namespace BalancedLift

variable {W : Type} (s p h : W → W)
def f (x : W × W) := (s x.1,p x.1)
def g (x : W × W) := (p x.1,h x.1)

theorem edges (x y : W × W) :
    (f s p x = y ∧ g p h y = x) ↔
    (s x.1 = y.1 ∧ p y.1 = x.1 ∧ x.2 = h y.1 ∧ y.2 = p x.1) := by
  simp only [f,g,Prod.mk.injEq,Prod.ext_iff]
  constructor
  · rintro ⟨⟨a,b⟩,c,d⟩
    exact ⟨a,c,d.symm,b.symm⟩
  · rintro ⟨a,c,d,b⟩
    exact ⟨⟨a,b.symm⟩,c,d.symm⟩

theorem embedding (join : ∀ u v w, s u = v → p v = u → s v = w → p w = v →
    p u = h w) :
    ∃ e : W → W × W, Function.Injective e ∧ (∀ u, (e u).1 = u) ∧
    ∀ x y, (f s p x = y ∧ g p h y = x) ↔
      (s x.1 = y.1 ∧ p y.1 = x.1 ∧ e x.1 = x ∧ e y.1 = y) := by
  classical
  let e := fun u => (u,if p (s u) = u then h (s u) else p (p u))
  refine ⟨e,fun x y eq => congrArg Prod.fst eq,fun _ => rfl,?_⟩
  intro x y
  rw [edges]
  apply and_congr_right
  intro a
  apply and_congr_right
  intro b
  have start : (e x.1).2 = h y.1 := by simp [e,a,b]
  have finish : (e y.1).2 = p x.1 := by
    by_cases edge : p (s y.1) = y.1
    · simp [e,edge, join x.1 y.1 (s y.1) a b rfl edge]
    · simp [e,edge,b]
  constructor
  · rintro ⟨l,r⟩
    exact ⟨Prod.ext rfl (start.trans l.symm),Prod.ext rfl (finish.trans r.symm)⟩
  · rintro ⟨l,r⟩
    exact ⟨(congrArg Prod.snd l).symm.trans start,(congrArg Prod.snd r).symm.trans finish⟩

open Finset

-- A region must contain every reader of any address that it contains.
theorem pressure {I : Type} [DecidableEq I] (R A : Finset I)
    (uses : I → Finset (I × Bool))
    (four : ∀ a ∈ A, (uses a).card = 4)
    (once : ∀ a ∈ A, ∀ b ∈ A, a ≠ b → Disjoint (uses a) (uses b))
    (all : ∀ a ∈ A, ∀ pos ∈ uses a, pos.1 ∈ R) :
    2*A.card ≤ R.card := by
  have sub : A.biUnion uses ⊆ R ×ˢ (univ : Finset Bool) := by
    intro p h
    obtain ⟨a,ha,hp⟩ := mem_biUnion.mp h
    exact mem_product.mpr ⟨all a ha p hp, mem_univ _⟩
  have le := card_le_card sub
  have dis : Set.PairwiseDisjoint (A : Set I) uses := by
    intro a ha b hb ne
    exact once a ha b hb ne
  rw [card_biUnion dis,card_product] at le
  have eq : ∑ i ∈ A, (uses i).card = A.card*4 := by
    rw [sum_congr rfl four]
    simp
  rw [eq] at le
  have boolSize : (univ : Finset Bool).card = 2 := by decide
  rw [boolSize] at le
  omega

#print axioms edges
#print axioms embedding
#print axioms pressure
end BalancedLift
