import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The column tests for different blocks share one lift.
The scale of the other blocks can depend on the row. -/
namespace ProductRows

theorem positive_scale {w x : ℝ}
    (h : 0 ≤ (1+w^2)*(1+8*x*(x-1))) : 0 ≤ 1+8*x*(x-1) := by
  have p : 0 < 1+w^2 := by linarith [sq_nonneg w]
  by_contra! h'
  exact (not_lt_of_ge h) (mul_neg_of_pos_of_neg p h')

theorem separate {X : Type*} [TopologicalSpace X] (S : Set X)
    (t w : X → ℝ) (ht : Continuous t) {x y : X} (hx : x ∈ S) (hy : y ∈ S)
    (gap : t x + 1 ≤ t y)
    (hc : ∀ z ∈ S, 0 ≤ (1+(w z)^2)*(1+8*(t z-t x)*(t z-t x-1))) :
    connectedComponentIn S x ≠ connectedComponentIn S y := by
  intro same
  have hy' : y ∈ connectedComponentIn S x := same.symm ▸ mem_connectedComponentIn hy
  have hm : t x + 1/2 ∈ Set.Icc (t x) (t y) := ⟨by linarith, by linarith⟩
  obtain ⟨z, hz, he⟩ := isPreconnected_connectedComponentIn.intermediate_value
    (mem_connectedComponentIn hx) hy' ht.continuousOn hm
  have h := positive_scale (hc z (connectedComponentIn_subset S x hz))
  rw [he] at h
  linarith

theorem grid_injection {X I J : Type*} [TopologicalSpace X] (S : Set X)
    (t w : J → X → ℝ) (ht : ∀ j, Continuous (t j))
    (p : I → X) (hp : ∀ i, p i ∈ S)
    (hs : ∀ i l, i ≠ l →
      ∃ j, t j (p i) + 1 ≤ t j (p l) ∨ t j (p l) + 1 ≤ t j (p i))
    (hc : ∀ j i, ∀ z ∈ S, 0 ≤ (1+(w j z)^2)*
      (1+8*(t j z-t j (p i))*(t j z-t j (p i)-1))) :
    Function.Injective (fun i => connectedComponentIn S (p i)) := by
  intro i l he
  by_contra h
  obtain ⟨j, a|b⟩ := hs i l h
  · exact separate S (t j) (w j) (ht j) (hp i) (hp l) a (hc j i) he
  · exact separate S (t j) (w j) (ht j) (hp l) (hp i) b (hc j l) he.symm

#print axioms positive_scale
#print axioms separate
#print axioms grid_injection
end ProductRows
