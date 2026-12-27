import Std

namespace PlaneStarts

-- C is a layer filtered by continuation. R takes one continuing step.
-- r is the common far exit, p the desired near exit.
def select {α : Type} (C : α → Prop) (R E : α → α → Prop) (x : α) : Prop :=
  C x ∧ ((∀ z, C z → z = x) ∨ ∃ y, R x y ∧ ∃ z, C z ∧ ¬ E z y)

theorem choose {α : Type} {C : α → Prop} {R E : α → α → Prop} {p r : α}
    (hp : C p)
    (forced : ∀ x, C x → x ≠ p → ∀ y, R x y → y = r)
    (common : ∀ x, C x → E x r)
    (outside : ∃ y, R p y ∧ ∀ x, C x → x ≠ p → ¬ E x y)
    (x : α) : select C R E x ↔ x = p := by
  constructor
  · rintro ⟨hx, test⟩
    by_cases eq : x = p
    · exact eq
    rcases test with h | ⟨y, hy, z, hz, hmiss⟩
    · exact (h p hp).symm
    · rw [forced x hx eq y hy] at hmiss
      exact (hmiss (common z hz)).elim
  · rintro rfl
    refine ⟨hp, ?_⟩
    by_cases h : ∃ z, C z ∧ z ≠ x
    · obtain ⟨z, hz, hn⟩ := h
      obtain ⟨y, hy, ho⟩ := outside
      exact Or.inr ⟨y, hy, z, hz, ho z hz hn⟩
    · exact Or.inl fun z hz => Classical.byContradiction fun hn => h ⟨z, hz, hn⟩

-- The graph argument supplies the disjoint cover bound and containment.
theorem tight (k c n z : Nat) (hk : 1 ≤ k)
    (cover : c * (2 + 6 * (10 * (k-1) + 18)) ≤ n)
    (paid : z ≤ c * (1 + 6 * (5 * (k-1) + 9)))
    (balance : 2 * z = n) :
    n = c * (60*k + 50) ∧ z = c * (1 + 6 * (5 * (k-1) + 9)) := by
  have cost : 2 + 6 * (10 * (k-1) + 18) = 60*k + 50 := by omega
  have votes : 2 * (1 + 6 * (5 * (k-1) + 9)) = 60*k + 50 := by omega
  have h : 2 * (c * (1 + 6 * (5 * (k-1) + 9))) = c * (60*k + 50) := by
    rw [Nat.mul_left_comm, votes]
  rw [cost] at cover
  omega

#print axioms choose
#print axioms tight

end PlaneStarts
