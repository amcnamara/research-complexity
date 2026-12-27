import Mathlib.Combinatorics.SetFamily.KruskalKatona
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! For the two conditional graphs at one endpoint, the two remaining
    elements of the sampled triple are the same edge. -/
namespace TripleOverlap
open Finset
open scoped Classical

variable {n : ℕ}
abbrev Graph (n : ℕ) := Finset (Finset (Fin n))

noncomputable def hits (P : Graph n) : Graph n :=
  P.filter (fun e => ∀ a ∈ P, ¬Disjoint e a)

theorem alternative (P M : Graph n) (e : Finset (Fin n))
    (p : e ∈ P) (m : e ∈ M)
    (order : ∀ a ∈ P, ∀ b ∈ M, Disjoint e a → Disjoint e b → False) :
    e ∈ hits P ∨ e ∈ hits M := by
  by_cases h : ∀ a ∈ P, ¬Disjoint e a
  · exact .inl (mem_filter.mpr ⟨p,h⟩)
  push_neg at h
  obtain ⟨a,pa,da⟩ := h
  exact .inr (mem_filter.mpr ⟨m, fun b mb db => order a pa b mb da db⟩)

theorem count (P : Graph n) (big : 4 ≤ n)
    (pairs : ∀ a ∈ P, a.card = 2) :
    (hits P).card ≤ n - 1 := by
  have h : (↑(hits P) : Set (Finset (Fin n))).Intersecting := by
    intro a ha b hb
    exact (mem_filter.mp ha).2 b (mem_filter.mp hb).1
  have k : (↑(hits P) : Set (Finset (Fin n))).Sized 2 := by
    intro a ha
    exact pairs a (mem_filter.mp ha).1
  simpa using Finset.erdos_ko_rado h k (by omega)

theorem matching_count (P : Graph n)
    (matchEdges : ∀ a ∈ P, ∀ b ∈ P, a ≠ b → Disjoint a b) :
    (hits P).card ≤ 1 := by
  refine Finset.card_le_one.mpr ?_
  intro a ha b hb
  by_contra h
  exact (mem_filter.mp ha).2 b (mem_filter.mp hb).1
    (matchEdges a (mem_filter.mp ha).1 b (mem_filter.mp hb).1 h)

def maj (a b c : Bool) := (a && b) || ((a || b) && c)

theorem common (a b c d e f : Bool) (low : maj a b c = true) (high : maj d e f = true) :
    ((a && d) || (b && e) || (c && f)) = true := by
  revert low high
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

theorem prediction (U W p err : ℝ) (sum : U + W ≤ 1 + err) :
    (p ≤ U → p - err/2 ≤ (U + (1-W))/2) ∧
    (p ≤ W → p - err/2 ≤ (W + (1-U))/2) := by
  constructor <;> intro <;> linarith

#print axioms alternative
#print axioms count
#print axioms matching_count
#print axioms common
#print axioms prediction
end TripleOverlap
