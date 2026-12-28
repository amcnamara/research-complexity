import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Group.Defs

namespace MixedGuards
open Finset

/-- A codimension-one span is specified by a kernel predicate S and
    its two cosets. In characteristic two, adding the distinguished
    column to a permitted combination reaches the target. -/
theorem pivot {V : Type*} [AddCommGroup V] (two : ∀ x : V, x + x = 0)
    (S : V → Prop) (e x : V) (miss : ¬ S e) (out : ¬ S x)
    (cosets : ∀ y, S y ∨ S (e + y)) (enabled : Prop) :
    (S e ∨ (enabled ∧ ∃ y, S y ∧ y + x = e)) ↔ enabled := by
  constructor
  · rintro (h | h)
    · exact (miss h).elim
    exact h.1
  · intro h
    exact Or.inr ⟨h, e + x, (cosets x).resolve_left out, by rw [add_assoc, two, add_zero]⟩

variable {ι : Type*}

/-- One selected wire for every class, including any dummy classes.
    No chosen position is queried, and the selection is injective. -/
theorem select {C : Type*} (sites : C → Finset ι) (read : Finset ι)
    (many : ∀ c, read.card < (sites c).card)
    (separate : ∀ i j, i ≠ j → Disjoint (sites i) (sites j)) :
    ∃ a : C → ι, Function.Injective a ∧ ∀ c, a c ∈ sites c ∧ a c ∉ read := by
  have ex (c : C) : ∃ i, i ∈ sites c ∧ i ∉ read := by
    by_contra h
    have sub : sites c ⊆ read := by
      intro i hi
      exact Classical.byContradiction fun hn => h ⟨i, hi, hn⟩
    exact Nat.not_le_of_lt (many c) (card_le_card sub)
  let a := fun c => Classical.choose (ex c)
  have good (c : C) : a c ∈ sites c ∧ a c ∉ read := Classical.choose_spec (ex c)
  refine ⟨a, ?_, good⟩
  intro i j h
  by_contra ne
  exact disjoint_left.mp (separate i j ne) (good i).1 (h.symm ▸ (good j).1)

variable [DecidableEq ι]

inductive Tree (ι : Type*) where
  | leaf : Bool → Tree ι
  | query : ι → Tree ι → Tree ι → Tree ι

def Tree.run (x : ι → Bool) : Tree ι → Bool
  | .leaf b => b
  | .query i t f => if x i then t.run x else f.run x

def Tree.probes (x : ι → Bool) : Tree ι → Finset ι
  | .leaf _ => ∅
  | .query i t f => insert i (if x i then t.probes x else f.probes x)

theorem replay (t : Tree ι) (x y : ι → Bool)
    (agree : ∀ i ∈ t.probes x, x i = y i) : t.run x = t.run y := by
  induction t with
  | leaf => rfl
  | query i t f ht hf =>
    have eq := agree i (by simp [Tree.probes])
    cases val : x i with
    | true =>
      have vy := eq.symm.trans val
      simp only [Tree.run, val, vy, if_true]
      exact ht fun a ha => agree a (by simp [Tree.probes, val, ha])
    | false =>
      have vy := eq.symm.trans val
      simp only [Tree.run, val, vy, Bool.false_eq_true, if_false]
      exact hf fun a ha => agree a (by simp [Tree.probes, val, ha])

/-- In a low-level common cell all changed positions have identical
    membership. In an early level both counts are bounded by n.
    A sparse support misses both sets. -/
def tolerated (A B S : Finset ι) (n d u : ℕ) : Prop :=
  (Disjoint A S ∧ Disjoint B S) ∨
  (u = d ∧ (A ⊆ S ∧ B ⊆ S)) ∨ u = n

theorem score (A B S : Finset ι) (n d u old now : ℕ)
    (window : B.card ≤ A.card ∧ A.card < B.card + d ∧ A.card ≤ n)
    (ok : tolerated A B S n d u)
    (change : now + (B ∩ S).card = old + (A ∩ S).card) :
    old ≤ now + u ∧ now ≤ old + u := by
  have ha := card_le_card (inter_subset_left (s₁ := A) (s₂ := S))
  have hb := card_le_card (inter_subset_left (s₁ := B) (s₂ := S))
  rcases ok with h | ⟨rfl, ha', hb'⟩ | rfl
  · rw [disjoint_iff_inter_eq_empty.mp h.1, disjoint_iff_inter_eq_empty.mp h.2,
      card_empty] at change
    omega
  · rw [inter_eq_left.mpr ha', inter_eq_left.mpr hb'] at change
    omega
  omega

/-- The comparison side can be read in either polarity. -/
def threshold (T : ℕ) (f : Bool → Bool) (x : ℕ) := f (decide (T ≤ x))

/-- The prefix dependency is one-sided. Each statement is required
    only when both words reach the same previous prefix. -/
def guarded (p q : ℕ → Bool) (A B : Finset ι) (n d k : ℕ) : Prop :=
  ∀ i < k, (∀ j < i, p j = q j) →
  (∃ (t : Tree ι) (x y : ι → Bool),
     Disjoint (A ∪ B) (t.probes x) ∧ (∀ a, a ∉ A ∪ B → x a = y a) ∧
     p i = t.run x ∧ q i = t.run y) ∨
  (∃ (S : Finset ι) (u old now T : ℕ) (f : Bool → Bool),
    tolerated A B S n d u ∧ now + (B ∩ S).card = old + (A ∩ S).card ∧
    (T + u ≤ old ∨ old + u < T) ∧
    p i = threshold T f old ∧ q i = threshold T f now)

theorem identical (p q : ℕ → Bool) (A B : Finset ι) (n d k : ℕ)
    (window : B.card ≤ A.card ∧ A.card < B.card + d ∧ A.card ≤ n)
    (guard : guarded p q A B n d k) :
    ∀ i < k, p i = q i := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    rcases guard i hi (fun j hj => ih j hj (by omega)) with
        ⟨t, x, y, avoid, outside, h1, h2⟩ | ⟨S, u, old, now, T, f, ok, eq, slack, e1, e2⟩
    · rw [h1, h2]
      exact replay t x y fun a ha => outside a (fun h => disjoint_left.mp avoid h ha)
    have change := score A B S n d u old now window ok eq
    have hit : T ≤ old ↔ T ≤ now := by omega
    rw [e1, e2]
    simp only [threshold, hit]

#print axioms pivot
#print axioms select
#print axioms replay
#print axioms score
#print axioms identical

end MixedGuards
