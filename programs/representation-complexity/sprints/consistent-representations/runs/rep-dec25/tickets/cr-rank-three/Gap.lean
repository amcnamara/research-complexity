import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! An intervening negative value separates components of any lift.
The numerical component upper bound in the notes uses Milnor's theorem. -/
namespace AlternatingRows

theorem parity_shift (x y : ℝ) :
    (2*x-(2*y+1))^2-1 = 4*(x-y)*(x-y-1) := by ring

theorem separate {X : Type*} [TopologicalSpace X] (S : Set X) (t : X → ℝ)
    (ht : Continuous t) {x y : X} (hx : x ∈ S) (hy : y ∈ S)
    (hxy : t x + 1 ≤ t y) {T : ℝ} (hT : 4 < T)
    (hc : ∀ z ∈ S, 0 ≤ 1 + T*(t z - t x)*(t z - t x - 1)) :
    connectedComponentIn S x ≠ connectedComponentIn S y := by
  intro same
  have hy' : y ∈ connectedComponentIn S x := same.symm ▸ mem_connectedComponentIn hy
  have hm : t x + 1/2 ∈ Set.Icc (t x) (t y) := ⟨by linarith, by linarith⟩
  obtain ⟨z, hz, he⟩ := isPreconnected_connectedComponentIn.intermediate_value
    (mem_connectedComponentIn hx) hy' ht.continuousOn hm
  have h := hc z (connectedComponentIn_subset S x hz)
  rw [he] at h
  linarith

theorem component_injection {X I : Type*} [TopologicalSpace X] [LinearOrder I]
    (S : Set X) (t : X → ℝ) (ht : Continuous t) (w : I → X)
    (hw : ∀ i, w i ∈ S) (hs : ∀ i j, i < j → t (w i) + 1 ≤ t (w j))
    {T : ℝ} (hT : 4 < T)
    (hc : ∀ i, ∀ z ∈ S, 0 ≤ 1 + T*(t z - t (w i))*(t z - t (w i) - 1)) :
    Function.Injective (fun i => connectedComponentIn S (w i)) := by
  intro i j h
  rcases lt_trichotomy i j with lt|eq|gt
  · exact (separate S t ht (hw i) (hw j) (hs i j lt) hT (hc i) h).elim
  · exact eq
  · exact (separate S t ht (hw j) (hw i) (hs j i gt) hT (hc j) h.symm).elim

#print axioms parity_shift
#print axioms separate
#print axioms component_injection
end AlternatingRows
