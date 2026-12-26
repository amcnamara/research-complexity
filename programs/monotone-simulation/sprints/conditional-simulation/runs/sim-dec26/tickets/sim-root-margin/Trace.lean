import Masks

/- Necessity for tests using the full literal guard.  This direction
   never uses the separated-witness assumption. It can be made vacuous
   in Data by taking good = fun _ => False. -/
namespace SeedBands

variable {State Index Mask : Type} (D : Data State Index Mask)

structure Guards where
  requires : ∀ a N, D.gate a N → ∀ i, ¬D.present a i → N i
  deletes : ∀ a i b, D.useMask a i b → D.cleared (D.child a b) i
  retains : ∀ a i b, D.useMask a i b →
    ∀ j, D.cleared a j → D.cleared (D.child a b) j
  shrinks : ∀ a i b, D.useMask a i b →
    ∀ j, D.present (D.child a b) j → D.present a j

inductive Path : Nat → State → State → Prop where
  | stop {r a} : Path r a a
  | step {r a b z i} : D.useMask a i b → Path r (D.child a b) z → Path (r+1) a z

theorem guardedPath (g : Guards D) (T : List Index) (r p : Nat) (a : State)
    (enough : T.length ≤ r) (absent : ∀ i ∈ T, ¬D.present a i)
    (weight : D.wt a + T.length ≤ p + r) (pass : test D r a p) :
    ∃ z, Path D r a z ∧ D.yes z ∧
      ∀ i, D.cleared a i ∨ i ∈ T → D.cleared z i := by
  induction T generalizing r p a with
  | nil =>
    refine ⟨a, .stop, sound D r a p (by omega) pass, ?_⟩
    simp
  | cons i T ih =>
    simp only [List.length_cons] at enough weight
    simp only [List.mem_cons] at absent
    have off := absent i (Or.inl rfl)
    by_cases c : D.cleared a i
    · obtain ⟨z, path, valid, covers⟩ :=
        ih r p a (by omega) (fun j h => absent j (Or.inr h)) (by omega) pass
      refine ⟨z, path, valid, ?_⟩
      intro j h
      simp only [List.mem_cons] at h
      rcases h with h | rfl | h
      · exact covers j (.inl h)
      · exact covers _ (.inl c)
      · exact covers j (.inr h)
    cases r with
    | zero => omega
    | succ r =>
      rw [test] at pass
      obtain ⟨b, t, used, ht, paid, next⟩ := (g.requires a _ pass.2 i off).resolve_left c
      have pay := D.payOff a i b used off
      have hwt : D.wt (D.child a b) + T.length ≤ p - t + r := by omega
      have missed : ∀ j ∈ T, ¬D.present (D.child a b) j :=
        fun j h on => absent j (Or.inr h) (g.shrinks a i b used j on)
      obtain ⟨z, path, valid, covers⟩ :=
        ih r (p - t) _ (by omega) missed hwt next
      refine ⟨z, .step used path, valid, ?_⟩
      intro j h
      simp only [List.mem_cons] at h
      rcases h with h | rfl | h
      · exact covers j (.inl (g.retains a i b used j h))
      · exact covers _ (.inl (g.deletes _ _ _ used))
      · exact covers j (.inr h)

#print axioms guardedPath
end SeedBands
