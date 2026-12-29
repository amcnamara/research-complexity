import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic

/-! From partitions isolating changed vertices to a positive test per block. -/

namespace Blocks
open Classical

variable {V E A C I : Type} [Fintype V]

/-- Local strings may be indexed by every edge. Only incident values are tested. -/
structure Task (V E A : Type) where
  edge : V → V → E → Prop
  symm : ∀ u v e, edge u v e → edge v u e
  allow : V → (E → A) → Prop
  base : E → A
  weight : V → ℕ

variable (g : Task V E A)
abbrev Word (V E A : Type) := V → E → A

def Real (f : Word V E A) : Prop :=
  (∀ u, g.allow u (f u)) ∧ ∀ u v e, g.edge u v e → f u e = f v e

def changed (f : Word V E A) (u : V) : Prop :=
  ∃ v e, g.edge u v e ∧ f u e ≠ g.base e

noncomputable def charge (P : V → Prop) : ℕ :=
  ∑ u : V, if P u then g.weight u else 0

/-- An inactive block uses the reference on all incident edges. A paying
block is free on internal edges only. All blocks check their own predicates. -/
def Passed (p : V → C) (pay : C → Prop) (c : C) (f : Word V E A) : Prop :=
  (∀ u, p u = c → g.allow u (f u)) ∧
  ∀ u v e, p u = c → g.edge u v e →
    (p v = c → f u e = f v e) ∧
    (p v ≠ c → f u e = g.base e) ∧
    (¬ pay c → f u e = g.base e)

theorem glue (p : V → C) (pay : C → Prop)
    (passes : ∀ c, ∃ f, Passed g p pay c f) :
    ∃ f, Real g f ∧ charge g (changed g f) ≤ charge g (fun u => pay (p u)) := by
  let x := fun c => Classical.choose (passes c)
  have hx : ∀ c, Passed g p pay c (x c) := fun c => Classical.choose_spec (passes c)
  let f : Word V E A := fun u => x (p u) u
  refine ⟨f, ⟨fun u => (hx (p u)).1 u rfl, ?_⟩, ?_⟩
  · intro u v e huv
    have hu := (hx (p u)).2 u v e rfl huv
    change x (p u) u e = x (p v) v e
    by_cases h : p v = p u
    · rw [h]
      exact hu.1 h
    · have hv := (hx (p v)).2 v u e rfl (g.symm u v e huv)
      exact (hu.2.1 h).trans (hv.2.1 (Ne.symm h)).symm
  · apply Finset.sum_le_sum
    intro u _
    by_cases h : changed g f u
    · obtain ⟨v, e, a, b⟩ := id h
      have hp : pay (p u) := by
        by_contra hn
        exact b ((hx (p u)).2 u v e rfl a |>.2.2 <| hn)
      simp [h, hp]
    · simp [h]

/-- The hypothesis can be supplied by isolating the support with a green
neighborhood complement and paying for its green components. -/
def Hits (p : I → V → C) (green : I → C → Prop) (W : ℕ) : Prop :=
  ∀ S : V → Prop, charge g S ≤ W →
    ∃ (i : I) (pay : C → Prop), (∀ c, pay c → green i c) ∧
      (∀ u, pay (p i u) ↔ S u) ∧
      (∀ u v e, g.edge u v e → S u → S v → p i u = p i v)

theorem exactUnion (p : I → V → C) (green : I → C → Prop) (W : ℕ)
    (h : Hits g p green W) :
    (∃ f, Real g f ∧ charge g (changed g f) ≤ W) ↔
    ∃ (i : I) (pay : C → Prop), (∀ c, pay c → green i c) ∧ charge g (fun u => pay (p i u)) ≤ W ∧
      ∀ c, ∃ f, Passed g (p i) pay c f := by
  constructor
  · rintro ⟨f, ⟨ok, eq⟩, hc⟩
    obtain ⟨i, pay, yes, hp, linked⟩ := h (changed g f) hc
    refine ⟨i, pay, yes, ?_, ?_⟩
    · have e : (fun u => pay (p i u)) = changed g f :=
        funext fun u => propext (hp u)
      rwa [e]
    · intro c
      refine ⟨f, fun u _ => ok u, ?_⟩
      intro u v e hu adj
      refine ⟨fun _ => eq u v e adj, ?_, ?_⟩
      · intro hv
        by_contra bad
        have off : f v e ≠ g.base e := (eq u v e adj) ▸ bad
        exact hv ((linked u v e adj ⟨v, e, adj, bad⟩
          ⟨u, e, g.symm u v e adj, off⟩).symm.trans hu)
      · intro no
        by_contra bad
        exact no (hu ▸ (hp u).2 ⟨v, e, adj, bad⟩)
  · rintro ⟨i, pay, _, hc, passes⟩
    obtain ⟨f, ok, bound⟩ := glue g (p i) pay passes
    exact ⟨f, ok, bound.trans hc⟩

#print axioms glue
#print axioms exactUnion
end Blocks

namespace Budget

structure OptionPair where
  idle : Prop
  active : Prop
  weight : ℕ

/-- A derivation names an option per block and its exact total. -/
inductive Pays : List OptionPair → ℕ → Prop
  | empty : Pays [] 0
  | idle {a rest c} : OptionPair.idle a → Pays rest c → Pays (a :: rest) c
  | active {a rest c} : OptionPair.active a → Pays rest c → Pays (a :: rest) (a.weight + c)

def cell : List OptionPair → ℕ → Prop
  | [], _ => True
  | a :: rest, t =>
    (cell rest t ∧ a.idle) ∨
    (a.weight ≤ t ∧ cell rest (t - a.weight) ∧ a.active)

theorem exactPrice (xs : List OptionPair) (t : ℕ) :
    cell xs t ↔ ∃ c ≤ t, Pays xs c := by
  induction xs generalizing t with
  | nil =>
    exact ⟨fun _ => ⟨0, Nat.zero_le _, .empty⟩, fun _ => trivial⟩
  | cons a rest ih =>
    simp only [cell, ih]
    constructor
    · rintro (⟨⟨c, hc, paid⟩, ok⟩ | ⟨_, ⟨c, hc, paid⟩, ok⟩)
      · exact ⟨c, hc, .idle ok paid⟩
      · exact ⟨_, by omega, .active ok paid⟩
    · rintro ⟨c, hc, paid⟩
      cases paid with
      | idle ok paid => exact .inl ⟨⟨_, hc, paid⟩, ok⟩
      | @active _ _ b ok paid => exact .inr ⟨by omega, ⟨b, by omega, paid⟩, ok⟩

#print axioms exactPrice
end Budget
