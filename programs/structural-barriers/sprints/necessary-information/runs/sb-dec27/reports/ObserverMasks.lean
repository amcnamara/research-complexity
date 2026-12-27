/-! The residual decoder uses a common comparison for intersecting tiles.
The true tile need not be the one that the reader can identify. -/

namespace ObserverMasks

variable {I L : Type}

/-- Each use of an edge has to agree with one shared comparison.
The diagonal plays the role of the comparison for a single tile. -/
def retained (touch : I → I → Prop) (cmp : I → I → Bool) (i : I) : Prop :=
  ∀ j, touch i j → cmp i j = cmp i i

theorem read_overlap (touch : I → I → Prop) (cmp : I → I → Bool)
    (symm : ∀ i j, touch i j → cmp i j = cmp j i)
    (i : I) (s : Bool) (right : ∀ j, touch i j → cmp i j = s)
    (loop : touch i i) (swap : ∀ j, touch j i → touch i j) :
    retained touch cmp i ∧
    ∀ j, touch j i → retained touch cmp j → cmp j j = s := by
  constructor
  · intro j hj
    exact (right j hj).trans (right i loop).symm
  · intro j hji live
    exact (live i hji).symm.trans ((symm j i hji).trans (right j (swap j hji)))

/-- At the reader's question, every undefeated label has the correct bit.
No relation on pairs of wrong labels needs to be transitive. -/
theorem read_label (bit : L → Bool) (loses : L → L → Prop)
    (actual : L) (wins : ∀ j, bit j ≠ bit actual → loses j actual)
    (safe : ∀ j, ¬ loses actual j) :
    (∃ j, ∀ k, ¬ loses j k) ∧ ∀ j, (∀ k, ¬ loses j k) → bit j = bit actual := by
  refine ⟨⟨actual, safe⟩, ?_⟩
  intro j hj
  exact Classical.byContradiction fun ne => hj actual (wins j ne)

#print axioms read_overlap
#print axioms read_label
end ObserverMasks
