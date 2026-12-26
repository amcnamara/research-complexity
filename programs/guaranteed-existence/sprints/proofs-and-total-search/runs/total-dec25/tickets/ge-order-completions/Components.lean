import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OrderingCompletions
open Finset

section Graph
variable {V : Type*} [DecidableEq V]
def attach (F : V → V → Prop) (v : V) (J : Finset V) (x y : V) : Prop :=
  F x y ∨ (x = v ∧ y ∈ J) ∨ (y = v ∧ x ∈ J)

/-- In (22) exactly the full star creates a universal vertex,
and this vertex is unique. F is extended by an isolated vertex v. -/
theorem universal [Fintype V] (F : V → V → Prop) (v : V) (J : Finset V)
    (outside : ∀ y, ¬F v y) (noLoop : v ∉ J)
    (missing : ∀ x, x ≠ v → ∃ y, y ≠ v ∧ y ≠ x ∧ ¬F x y) (x : V) :
    (∀ y, y ≠ x → attach F v J x y) ↔ x = v ∧ J = univ.erase v := by
  constructor
  · intro h
    have he : x = v := by
      by_contra hx
      obtain ⟨y, hyv, hyx, hxy⟩ := missing x hx
      rcases h y hyx with edge | ⟨eq, _⟩ | ⟨eq, _⟩
      · exact hxy edge
      · exact hx eq
      · exact hyv eq
    subst x
    refine ⟨rfl, ?_⟩
    ext y
    simp only [mem_erase, mem_univ, and_true]
    constructor
    · intro hy ey
      exact noLoop (ey ▸ hy)
    · intro ne
      rcases h y ne with edge | ⟨_, hy⟩ | ⟨eq, _⟩
      · exact (outside y edge).elim
      · exact hy
      · exact (ne eq).elim
  · rintro ⟨rfl, rfl⟩ y hy
    exact Or.inr (Or.inl ⟨rfl, mem_erase.mpr ⟨hy, mem_univ _⟩⟩)

/-- A full-star correction cannot touch the prescribed low-cover moments. -/
theorem correctionFree (F : V → V → Prop) (v : V) (J : Finset V) (k : ℕ)
    (large : k < J.card)
    (away : ∀ x y, F x y → x ≠ v ∧ y ≠ v)
    (cost : ∀ A : Finset V, (∀ x y, F x y → x ∈ A ∨ y ∈ A) → k ≤ A.card)
    (C : Finset V) (covers : ∀ x y, attach F v J x y → x ∈ C ∨ y ∈ C) :
    k < C.card := by
  by_cases hv : v ∈ C
  · have h : k ≤ (C.erase v).card := by
      apply cost
      intro x y e
      exact (covers x y (Or.inl e)).imp
        (fun hx => mem_erase.mpr ⟨(away x y e).1, hx⟩)
        (fun hy => mem_erase.mpr ⟨(away x y e).2, hy⟩)
    exact lt_of_le_of_lt h (card_erase_lt_of_mem hv)
  · exact lt_of_lt_of_le large (card_le_card (show J ⊆ C from
      fun y hy => (covers v y (Or.inr (Or.inl ⟨rfl, hy⟩))).resolve_left hv))
end Graph

/-- The source intersection is zero if the correction in (22) was made
and all proper terms are protected by the absence of a universal vertex. -/
theorem starSum {I : Type*} [DecidableEq I] (s : Finset I) (full : I)
    (f g : I → ℝ) (mem : full ∈ s)
    (proper : ∀ i ∈ s.erase full, g i = f i)
    (corr : g full = -∑ i ∈ s.erase full, f i) :
    ∑ i ∈ s, g i = 0 := by
  rw [← sum_erase_add _ g mem, sum_congr rfl proper, corr, add_neg_cancel]

/-- Exponent calculation in (17). C absorbs the constant in the binomial
estimate, X is log candidate count, U is the active cover size. -/
theorem placementRate (Z U B L X C : ℝ) (hz : 0 ≤ Z) (hb : Z ≤ B) :
    Z * (L - X - C) ≤ U * Z + B * max 0 (L - U - X - C) := by
  have h := mul_le_mul_of_nonneg_left (le_max_right (0:ℝ) (L-U-X-C)) hz
  have h' := mul_le_mul_of_nonneg_right hb (le_max_left (0:ℝ) (L-U-X-C))
  linarith only [h, h']

#print axioms universal
#print axioms correctionFree
#print axioms starSum
#print axioms placementRate
end OrderingCompletions
