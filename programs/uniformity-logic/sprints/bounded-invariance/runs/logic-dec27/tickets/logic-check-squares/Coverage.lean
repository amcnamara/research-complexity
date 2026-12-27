import Mathlib.Data.Finset.Card

/-!
A separate one-isolate argument using the boundary of the voting cells.
No field rule, commutation or prior existence of a corner is assumed.
-/
namespace VotingCells
open Finset

variable {V : Type} [DecidableEq V] {N U : Finset V} {E : V → V → Prop}

/-- Every edge from the union into its complement would have to reach
    a checked destination with at least two vertices outside the union. -/
def Boundary (N U : Finset V) (E : V → V → Prop) : Prop :=
  ∀ x ∈ U, ∀ y ∈ N, E x y → y ∉ U → ∃ z ∈ N, z ∉ U ∧ z ≠ y

theorem cover (sub : U ⊆ N) (small : #N ≤ #U + 1)
    (neighbor : ∀ y ∈ N, ∃ x ∈ N, E x y ∧ x ≠ y) (boundary : Boundary N U E) :
    U = N := by
  have count := card_sdiff_add_card_eq_card sub
  have one : #(N \ U) ≤ 1 := by omega
  have collide : ∀ y ∈ N, y ∉ U → ∀ z ∈ N, z ∉ U → z = y := by
    intro y hy yu z hz zu
    exact card_le_one.mp one z (mem_sdiff.mpr ⟨hz,zu⟩) y (mem_sdiff.mpr ⟨hy,yu⟩)
  apply Subset.antisymm sub
  intro y hy
  apply Classical.byContradiction
  intro yu
  obtain ⟨x,hx,edge,ne⟩ := neighbor y hy
  have xu : x ∈ U := by
    apply Classical.byContradiction
    intro out
    exact ne (collide y hy yu x hx out)
  obtain ⟨z,hz,zu,diff⟩ := boundary x xu y hy edge yu
  exact diff (collide y hy yu z hz zu)

/-- j isolates, b successful nonisolated starts, a corners, d missed
    eligible positions, k = number of voting cells times half block cost.
    The two decompositions use only the cells carrying actual votes. -/
theorem forced (sub : U ⊆ N)
    (neighbor : ∀ y ∈ N, ∃ x ∈ N, E x y ∧ x ≠ y) (boundary : Boundary N U E)
    {j b a d k : ℕ} (iso : 0 < j)
    (size : #U + a = 2*k) (tails : b + d + a = k)
    (half : 2 * (b + if j = 1 then 1 else 0) = #N + j) :
    j = 1 ∧ U = N ∧ d = 0 ∧ a = 1 ∧ #N + j = 2*k := by
  have le := card_le_card sub
  have eq : j = 1 := by
    by_contra h
    rw [if_neg h] at half
    omega
  rw [if_pos eq] at half
  have full := cover sub (by omega) neighbor boundary
  subst U
  exact ⟨eq, rfl, by omega, by omega, by omega⟩

#print axioms cover
#print axioms forced
end VotingCells
