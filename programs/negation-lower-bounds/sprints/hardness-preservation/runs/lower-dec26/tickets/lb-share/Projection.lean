import Tensor
import Mathlib.Tactic.FinCases

/-! Tensor is the pinned file from neg-share-proof. See checks.md for reproduction. -/
namespace ShareProjection
open TaggedPrice

/-- Signed cubes on the two sides of non-disjointness. -/
theorem costs {d t : ℕ} (P Q : Fin t → Side d) (c : Fin t → ℝ)
    (h : ∀ x y : Word d, 1 - tensor d localD x y =
      ∑ j, c j * side (P j) x * side (Q j) y) :
    2 ^ d ≤ t + 1 ∧ (2 : ℝ) ^ d ≤ 1 + ∑ j, |c j| := by
  let full : Side d := fun _ _ => true
  let P' : Fin (t+1) → Side d := Fin.cons full P
  let Q' : Fin (t+1) → Side d := Fin.cons full Q
  let c' : Fin (t+1) → ℝ := Fin.cons 1 (fun i => -c i)
  have rep : Represents P' Q' c' := by
    intro x y
    rw [Fin.sum_univ_succ]
    have all (z : Word d) : side full z = 1 := by simp [side, full, val]
    simp only [c', P', Q', Fin.cons_zero, Fin.cons_succ, all, mul_one,
      neg_mul, Finset.sum_neg_distrib, ← h x y]
    ring
  exact ⟨support P' Q' c' rep, by
    have m := mass P' Q' c' rep
    rw [Fin.sum_univ_succ] at m
    simpa [c'] using m⟩

/-- Vertex types for the clique restriction. -/
inductive Vertex (z a b : ℕ) where
  | pad : Fin z → Vertex z a b
  | left : Fin a → Vertex z a b
  | mid : Fin b → Vertex z a b
  | right : Fin a → Vertex z a b

open Vertex
variable {z a b : ℕ}
abbrev Slots (z : ℕ) := Fin z ⊕ Fin 3

def part : Vertex z a b → Slots z
  | pad u => .inl u
  | left _ => .inr 0
  | mid _ => .inr 1
  | right _ => .inr 2

variable (X Y : Fin a → Fin b → Prop)

def joins : Vertex z a b → Vertex z a b → Prop
  | pad i, pad j => i ≠ j
  | pad _, _ | _, pad _ => True
  | left i, mid j | mid j, left i => X i j
  | right i, mid j | mid j, right i => Y i j
  | left i, right k | right k, left i => i = k
  | _, _ => False

def clique (z : ℕ) : Prop :=
  ∃ f : Slots z → Vertex z a b, ∀ u v, u ≠ v → joins X Y (f u) (f v)

lemma part_ne {u v : Vertex z a b} (h : joins X Y u v) : part u ≠ part v := by
  cases u <;> cases v <;> simp_all [joins, part]

/-- With z universal vertices a clique of size z+3 is exactly a matching hit. -/
theorem clique_iff (z : ℕ) :
    clique X Y z ↔ ∃ i j, X i j ∧ Y i j := by
  constructor
  · rintro ⟨f, hf⟩
    have inj : Function.Injective (part ∘ f) := by
      intro u v eq
      by_contra h
      exact part_ne X Y (hf u v h) eq
    have surj := Finite.surjective_of_injective inj
    obtain ⟨u, hu⟩ := surj (.inr 0)
    obtain ⟨v, hv⟩ := surj (.inr 1)
    obtain ⟨w, hw⟩ := surj (.inr 2)
    change part (f u) = _ at hu
    change part (f v) = _ at hv
    change part (f w) = _ at hw
    have huv := hf u v (by rintro rfl; simp [hu] at hv)
    have hvw := hf v w (by rintro rfl; simp [hv] at hw)
    have huw := hf u w (by rintro rfl; simp [hu] at hw)
    obtain ⟨i, hi⟩ : ∃ i, f u = left i := by cases e : f u <;> simp_all [part]
    obtain ⟨j, hj⟩ : ∃ j, f v = mid j := by cases e : f v <;> simp_all [part]
    obtain ⟨k, hk⟩ : ∃ k, f w = right k := by cases e : f w <;> simp_all [part]
    rw [hi, hj] at huv
    rw [hj, hk] at hvw
    rw [hi, hk] at huw
    change i = k at huw
    subst k
    exact ⟨i, j, huv, hvw⟩
  · rintro ⟨i, j, hx, hy⟩
    let f : Slots z → Vertex z a b := Sum.elim pad (fun u =>
      if u = 0 then left i else if u = 1 then mid j else right i)
    refine ⟨f, ?_⟩
    rintro (u|u) (v|v) h
    · simpa [f, joins] using h
    · fin_cases v <;> simp [f, joins]
    · fin_cases u <;> simp [f, joins]
    · fin_cases u <;> fin_cases v <;> simp_all [f, joins]

#print axioms costs
#print axioms clique_iff
end ShareProjection
