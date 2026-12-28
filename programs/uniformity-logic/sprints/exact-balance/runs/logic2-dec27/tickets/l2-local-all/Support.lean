import Std

namespace AllVotes

variable {V E : Type} (D : V → E → Prop)
  (vote : V → (E → Prop) → Prop) (C : E → Prop)

def allEdges : E → Prop := fun _ => True

def covers (F : E → Prop) : Prop := ∀ e, C e → F e

def canChange (x : V) : Prop :=
  ¬vote x allEdges ∧ ∃ F, covers C F ∧ vote x F

/-- Either a change can be forced simultaneously at two independent
positive sites, or every vote is restored by adding only dependencies
of sites overlapping one chosen site. Vote means dissent. -/
theorem repair
    (locality : ∀ x F G, (∀ e, D x e → (F e ↔ G e)) → (vote x F ↔ vote x G))
    (protect : ∀ F, covers C F → ∀ x, vote x allEdges → vote x F) :
    (∃ x y F, x ≠ y ∧ ¬vote x allEdges ∧ ¬vote y allEdges ∧
      covers C F ∧ (∀ e, F e → C e ∨ D x e ∨ D y e) ∧ vote x F ∧ vote y F ∧
      ∀ z, vote z allEdges → vote z F) ∨
    (∃ F, covers C F ∧ (∀ z, vote z F ↔ vote z allEdges) ∧
      (F = C ∨ ∃ x, ∀ e, F e → C e ∨ ∃ y, D y e ∧ ∃ i, D x i ∧ D y i)) := by
  classical
  by_cases pair : ∃ x y, x ≠ y ∧ canChange vote C x ∧ canChange vote C y ∧
      ¬∃ i, D x i ∧ D y i
  · obtain ⟨x, y, ne, ⟨nx, A, ca, ax⟩, ⟨ny, B, cb, by'⟩, dis⟩ := pair
    let F := fun e => C e ∨ (D x e ∧ A e) ∨ (D y e ∧ B e)
    have cf : covers C F := fun _ h => Or.inl h
    refine Or.inl ⟨x, y, F, ne, nx, ny, cf, ?_, ?_, ?_, protect F cf⟩
    · intro e h
      exact h.imp_right (fun p => p.imp And.left And.left)
    · apply (locality x A F ?_).mp ax
      intro i dx
      exact ⟨fun a => Or.inr (Or.inl ⟨dx, a⟩),
        fun h => h.elim (ca i) (fun u => u.elim And.right
          (fun v => False.elim (dis ⟨i, dx, v.left⟩)))⟩
    · apply (locality y B F ?_).mp by'
      intro i dy
      exact ⟨fun b => Or.inr (Or.inr ⟨dy, b⟩),
        fun h => h.elim (cb i) (fun u => u.elim
          (fun v => False.elim (dis ⟨i, v.left, dy⟩)) And.right)⟩
  right
  by_cases some : ∃ x, canChange vote C x
  · obtain ⟨x, hx⟩ := some
    let F := fun e => C e ∨ ∃ z, canChange vote C z ∧ D z e
    have cf : covers C F := fun _ h => Or.inl h
    refine ⟨F, cf, ?_, Or.inr ⟨x, ?_⟩⟩
    · intro z
      refine ⟨fun v => ?_, protect F cf z⟩
      refine Classical.byContradiction fun h => ?_
      have cz : canChange vote C z := ⟨h, F, cf, v⟩
      exact h ((locality z F allEdges
        (fun i d => ⟨fun _ => trivial, fun _ => Or.inr ⟨z, cz, d⟩⟩)).mp v)
    · intro e h
      rcases h with c | ⟨z, cz, d⟩
      · exact Or.inl c
      refine Or.inr ⟨z, d, ?_⟩
      by_cases eq : x = z
      · subst z
        exact ⟨e, d, d⟩
      exact Classical.byContradiction fun dis => pair ⟨x, z, eq, hx, cz, dis⟩
  · have cc : covers C C := fun _ h => h
    refine ⟨C, cc, ?_, Or.inl rfl⟩
    intro z
    exact ⟨fun v => Classical.byContradiction
      (fun h => some ⟨z, h, C, cc, v⟩), protect C cc z⟩

#print axioms repair
end AllVotes
