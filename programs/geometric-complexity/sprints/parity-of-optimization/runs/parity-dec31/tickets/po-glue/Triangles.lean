import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Tactic.Linarith

open Finset

namespace TriangleCost

/-- G is the graph remaining after marking at most one pair per internal
    direction. Its extremal bound is Mantel's theorem. -/
theorem unmarked {V : Type*} [Fintype V] [Nonempty V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj]
    (tri : ∀ x y z, G.Adj x y → G.Adj y z → ¬G.Adj x z) :
    4 * G.edgeFinset.card ≤ (Fintype.card V)^2 := by
  obtain ⟨x, hx⟩ := G.exists_maximal_degree_vertex
  let A := G.neighborFinset x
  have a : ∑ y ∈ A, G.degree y ≤ A.card * (Aᶜ).card := by
    calc
      _ ≤ ∑ _y ∈ A, (Aᶜ).card := by
        refine sum_le_sum (fun y hy => ?_)
        rw [← G.card_neighborFinset_eq_degree]
        refine card_le_card (fun z hz => mem_compl.mpr (fun h => ?_))
        exact tri x y z ((G.mem_neighborFinset x y).mp hy)
          ((G.mem_neighborFinset y z).mp hz) ((G.mem_neighborFinset x z).mp h)
      _ = _ := by simp
  have b : ∑ y ∈ Aᶜ, G.degree y ≤ (Aᶜ).card * A.card := by
    calc
      _ ≤ ∑ _y ∈ Aᶜ, A.card := by
        refine sum_le_sum (fun y _ => ?_)
        exact (G.degree_le_maxDegree y).trans_eq hx
      _ = _ := by simp
  have ab := add_le_add a b
  rw [sum_add_sum_compl, G.sum_degrees_eq_twice_card_edges] at ab
  rw [← card_add_card_compl A]
  nlinarith [sq_nonneg ((A.card : ℤ) - (Aᶜ).card)]

/-- The parity rule anchored at one vertex reconstructs the two classes.
    Inputs encode whether each of the three sides has a generator. -/
theorem classes (u v w : Bool)
    (odd : (u ^^ v ^^ w) = true) : w = (u == v) := by
  revert odd
  cases u <;> cases v <;> cases w <;> decide

/-- The two full sides of a matching wall see their unique common pair sum.
    With another incident edge the selected pair sum is different. -/
theorem pairSum (a b c d : ℤ)
    (tie : a = b) (hc : c < a) (hd : d < a) :
    a + c < a + b ∧ b + c < a + b ∧ c + d < a + b ∧ a + c ≠ a + b := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

#print axioms unmarked
#print axioms classes
#print axioms pairSum
end TriangleCost
