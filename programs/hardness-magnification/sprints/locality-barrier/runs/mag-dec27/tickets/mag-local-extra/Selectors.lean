/-! Exact behavior of the three selectors in encoding.md.
The index table only needs surjectivity along every row and column. -/
namespace ExtraQuery
variable {I : Type}
abbrev Word (I : Type) := I → Bool

def first (a b z : Word I) (r : I) : Prop :=
  if a r = b r then a = b else if a r = z r then a = z else b = z

def helper (a b c z : Word I) (r : I) : Prop :=
  if a r = b r then a = b else c = z

def quiet (A B C : I → Word I) (z : Word I) (coord : I → I → I) : Prop :=
  ∀ i j, ¬ first (A i) (B j) z (coord i j) ∧
    ¬ helper (B j) (C i) (A i) z (coord i j) ∧
    ¬ helper (A i) (C j) (B j) z (coord i j)

theorem selectors (A B C : I → Word I) (z : Word I) (coord : I → I → I)
    (row : ∀ i r, ∃ j, coord i j = r) (col : ∀ j r, ∃ i, coord i j = r) :
    quiet A B C z coord ↔
    (∀ i j, A i ≠ B j ∧ B j ≠ C i ∧ A i ≠ C j) ∧
    (∀ i, A i ≠ z) ∧ (∀ j, B j ≠ z) := by
  constructor
  · intro h
    have cross (i j : I) : A i ≠ B j ∧ B j ≠ C i ∧ A i ≠ C j := by
      obtain ⟨f, g, k⟩ := h i j
      exact ⟨fun e => f (by simp [first, e]), fun e => g (by simp [helper, e]),
        fun e => k (by simp [helper, e])⟩
    refine ⟨cross, ?_, ?_⟩
    · intro i e
      apply (cross i i).2.2
      funext r
      obtain ⟨j, rfl⟩ := row i r
      obtain ⟨f, g, _⟩ := h i j
      have ab : A i (coord i j) = B j (coord i j) := by
        apply Classical.byContradiction; intro hn
        exact f (by unfold first; rw [if_neg hn]; simp [e])
      have bc : B j (coord i j) = C i (coord i j) := by
        apply Classical.byContradiction; intro hn
        exact g (by unfold helper; rw [if_neg hn]; exact e)
      exact ab.trans bc
    · intro j e
      apply (cross j j).2.1
      funext r
      obtain ⟨i, rfl⟩ := col j r
      obtain ⟨f, _, k⟩ := h i j
      have ab : A i (coord i j) = B j (coord i j) := by
        apply Classical.byContradiction; intro hn
        apply f
        unfold first
        rw [if_neg hn, if_neg (by rw [← e]; exact hn)]
        exact e
      have ac : A i (coord i j) = C j (coord i j) := by
        apply Classical.byContradiction; intro hn
        exact k (by unfold helper; rw [if_neg hn]; exact e)
      exact ab.symm.trans ac
  · rintro ⟨cross, ha, hb⟩ i j
    obtain ⟨ab, bc, ac⟩ := cross i j
    simp [first, helper, ab, bc, ac, ha i, hb j]

end ExtraQuery

#print axioms ExtraQuery.selectors
