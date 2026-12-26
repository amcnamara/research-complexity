import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! A closed vertex has every source path blocked by a mark in S.
The rank argument uses only the source sets of a vertex and its children.
In an interval pyramid the source set is the interval itself. -/

namespace PathBarrier
open Finset

variable {V I : Type*} [DecidableEq V] [DecidableEq I]

inductive Closed (E : V → V → V → Prop) (S : Finset V) : V → Prop
  | marked {x} : x ∈ S → Closed E S x
  | join {x a b} : E x a b → Closed E S a → Closed E S b → Closed E S x

variable {E : V → V → V → Prop} {S T : Finset V} {x y z : V}

omit [DecidableEq V] in
theorem lift (h : Closed E T x) (sub : ∀ v ∈ T, Closed E S v) : Closed E S x := by
  induction h with
  | marked hx => exact sub _ hx
  | join he _ _ a b => exact .join he a b

structure Geometry (E : V → V → V → Prop) (src : V → Finset I) : Prop where
  join : ∀ {x a b}, E x a b → src x = src a ∪ src b
  left : ∀ {x a b}, E x a b → (src x).card ≤ (src a).card + 1
  right : ∀ {x a b}, E x a b → (src x).card ≤ (src b).card + 1

variable {src : V → Finset I}

def inside (src : V → Finset I) (S : Finset V) (x : V) :=
  S.filter fun v => src v ⊆ src x

omit [DecidableEq V] in
theorem covers (g : Geometry E src) (h : Closed E S x) {i : I} (hi : i ∈ src x) :
    ∃ v ∈ inside src S x, i ∈ src v := by
  induction h with
  | @marked x hx => exact ⟨x, mem_filter.mpr ⟨hx, Subset.rfl⟩, hi⟩
  | @join x a b he _ _ ha hb =>
    rw [g.join he] at hi
    rcases mem_union.mp hi with ia|ib
    · obtain ⟨v, hv, iv⟩ := ha ia
      obtain ⟨vs, va⟩ := mem_filter.mp hv
      exact ⟨v, mem_filter.mpr ⟨vs, by rw [g.join he]; exact va.trans subset_union_left⟩, iv⟩
    · obtain ⟨v, hv, iv⟩ := hb ib
      obtain ⟨vs, vb⟩ := mem_filter.mp hv
      exact ⟨v, mem_filter.mpr ⟨vs, by rw [g.join he]; exact vb.trans subset_union_right⟩, iv⟩

omit [DecidableEq V] in
theorem grow (g : Geometry E src) (h : Closed E S x)
    (sub : src y ⊆ src x) (step : (src x).card ≤ (src y).card + 1)
    (ih : (src y).card ≤ (inside src S y).card) :
    (src x).card ≤ (inside src S x).card := by
  have inc : inside src S y ⊆ inside src S x := by
    intro v hv
    obtain ⟨hs, hv'⟩ := mem_filter.mp hv
    exact mem_filter.mpr ⟨hs, hv'.trans sub⟩
  by_cases rev : src x ⊆ src y
  · exact (card_le_card rev).trans (ih.trans (card_le_card inc))
  obtain ⟨i, hx, hy⟩ := not_subset.mp rev
  obtain ⟨v, hv, iv⟩ := covers g h hx
  have strict : inside src S y ⊂ inside src S x := by
    refine ⟨inc, fun hsub => hy ?_⟩
    exact (mem_filter.mp (hsub hv)).2 iv
  have := card_lt_card strict
  omega

/-- Follow an affected child. Every new source forces a fresh mark
inside the parent but outside the child, by the covering lemma. -/
theorem cost (g : Geometry E src) (hs : (src z).card ≤ 1)
    (after : Closed E (insert z S) x) (before : ¬ Closed E S x) :
    (src x).card ≤ (inside src (insert z S) x).card := by
  induction after with
  | @marked x hx =>
    rcases mem_insert.mp hx with rfl|old
    · exact hs.trans (card_pos.mpr ⟨x, mem_filter.mpr ⟨hx, Subset.rfl⟩⟩)
    · exact (before (.marked old)).elim
  | @join x a b he ca cb ha hb =>
    have cur := Closed.join he ca cb
    by_cases h : Closed E S a
    · exact grow g cur (by rw [g.join he]; exact subset_union_right)
        (g.right he) (hb fun t => before (.join he h t))
    · exact grow g cur (by rw [g.join he]; exact subset_union_left) (g.left he) (ha h)

/-- On small monomials, inserting a source or a vertex whose two
predecessors are present preserves this direct Boolean test. -/
theorem toggle (g : Geometry E src)
    (legal : (src z).card ≤ 1 ∨ ∃ a ∈ S, ∃ b ∈ S, E z a b)
    (small : (insert z S).card < (src x).card) :
    Closed E (insert z S) x ↔ Closed E S x := by
  constructor
  · intro after
    rcases legal with source | ⟨a, ha, b, hb, he⟩
    · by_contra before
      have bound := cost g source after before
      exact (not_le.mpr small) (bound.trans (card_le_card (filter_subset _ _)))
    · apply lift after
      intro v hv
      rcases mem_insert.mp hv with rfl|h
      · exact .join he (.marked ha) (.marked hb)
      · exact .marked h
  · intro before
    exact lift before (fun v hv => .marked (mem_insert_of_mem hv))

omit [DecidableEq V] in
theorem empty (g : Geometry E src) (hne : (src x).Nonempty) :
    ¬ Closed E ∅ x := by
  intro h
  obtain ⟨_, hi⟩ := hne
  obtain ⟨_, hv, _⟩ := covers g h hi
  simp [inside] at hv

abbrev Vertex := ℕ × ℕ

def base (x : Vertex) : Finset ℕ := Icc x.1 x.2

def parents (x a b : Vertex) : Prop :=
  x.1 < x.2 ∧ a = (x.1+1, x.2) ∧ b = (x.1, x.2-1)

theorem intervals : Geometry parents base := by
  constructor
  · intro v a b h
    obtain ⟨h₁, rfl, rfl⟩ := h
    ext i
    simp only [base, mem_union, mem_Icc]
    omega
  · intro v a b h
    obtain ⟨h₁, rfl, rfl⟩ := h
    simp only [base, Nat.card_Icc]
    omega
  · intro v a b h
    obtain ⟨h₁, rfl, rfl⟩ := h
    simp only [base, Nat.card_Icc]
    omega

open scoped Classical in
noncomputable def value (n : ℕ) (S : Finset Vertex) : ℝ :=
  if Closed parents S (1,n) then 0 else 1

theorem one (n : ℕ) (hn : 1 ≤ n) : value n ∅ = 1 := by
  apply if_neg
  exact empty intervals ⟨1, mem_Icc.mpr ⟨le_rfl, hn⟩⟩

theorem sink (n : ℕ) (S : Finset Vertex) (h : (1,n) ∈ S) : value n S = 0 :=
  if_pos (.marked h)

theorem violation (n : ℕ) (z : Vertex) (S : Finset Vertex)
    (ok : z.1 = z.2 ∨ ∃ a ∈ S, ∃ b ∈ S, parents z a b)
    (budget : (insert z S).card < n) :
    value n S - value n (insert z S) = 0 := by
  have ok' : (base z).card ≤ 1 ∨ ∃ a ∈ S, ∃ b ∈ S, parents z a b := by
    rcases ok with h|h
    · left
      rw [base, Nat.card_Icc, h]
      omega
    · exact .inr h
  have ht := toggle intervals ok' (x := (1,n)) (by simpa [base] using budget)
  unfold value
  by_cases h : Closed parents S (1,n)
  · rw [if_pos h, if_pos (ht.mpr h), sub_self]
  · rw [if_neg h, if_neg (mt ht.mp h), sub_self]

#print axioms intervals
#print axioms one
#print axioms sink
#print axioms violation

#print axioms covers
#print axioms grow
#print axioms cost
#print axioms toggle
#print axioms empty

end PathBarrier
