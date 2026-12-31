import Mathlib.Topology.Order.OrderClosed

/- Index physical maximum wires by G and the finite list of slopes within
   each by S (repeat entries as needed). Keep even nonvertex images. -/
namespace ApexWall

variable {G S X Y R : Type*} [Preorder R]
def wide (score : G → S → X → R) (height : G → S → ℕ) : Set X :=
  ⋃ g, ⋃ i, ⋃ j, {_w | height g i ≠ height g j} ∩
    (⋂ t, {w | score g t w ≤ score g i w}) ∩
    (⋂ t, {w | score g t w ≤ score g j w})

variable [Finite G] [Finite S] [TopologicalSpace X] [TopologicalSpace R]
  [OrderClosedTopology R]

theorem closedWide (score : G → S → X → R) (height : G → S → ℕ)
    (hc : ∀ g i, Continuous (score g i)) : IsClosed (wide score height) := by
  unfold wide
  refine isClosed_iUnion_of_finite fun g => isClosed_iUnion_of_finite fun i =>
    isClosed_iUnion_of_finite fun j => IsClosed.inter (IsClosed.inter ?_ ?_) ?_
  · by_cases h : height g i = height g j <;> simp [h]
  · exact isClosed_iInter fun t => isClosed_le (hc g t) (hc g i)
  · exact isClosed_iInter fun t => isClosed_le (hc g t) (hc g j)

-- The section need not map generic points to generic points.
theorem sectionWidth (score : G → S → X → R) (height : G → S → ℕ)
    (hc : ∀ g i, Continuous (score g i)) (lift : Y → X)
    (tested : Set X) (walls : Set Y)
    (hw : tested ⊆ wide score height)
    (hl : ∀ y ∈ walls, lift y ∈ closure tested) :
    walls ⊆ wide (fun g i y => score g i (lift y)) height := by
  intro y hy
  have h := closure_minimal hw (closedWide score height hc) (hl y hy)
  simpa only [wide, Set.mem_iUnion, Set.mem_inter_iff, Set.mem_iInter,
    Set.mem_setOf_eq] using h

#print axioms closedWide
#print axioms sectionWidth
end ApexWall
