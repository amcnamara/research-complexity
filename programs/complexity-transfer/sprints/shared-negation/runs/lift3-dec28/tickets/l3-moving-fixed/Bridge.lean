import Mathlib.Data.Set.Lattice
import Mathlib.Data.Nat.Basic

namespace Bridge

/-- At most one genuinely varying coordinate per interacting region.
Every independent choice from the marginals can be realized jointly. -/
theorem independent {I X : Type} (ok : (I → X) → Prop)
    (nonempty : ∃ s, ok s)
    (one : ∀ i j, (∃ a b, ok a ∧ ok b ∧ a i ≠ b i) →
                  (∃ a b, ok a ∧ ok b ∧ a j ≠ b j) → i = j)
    (x : I → X) (marg : ∀ i, ∃ s, ok s ∧ s i = x i) : ok x := by
  obtain ⟨s, hs⟩ := nonempty
  by_cases eq : s = x
  · exact eq ▸ hs
  obtain ⟨i, hi⟩ := Function.ne_iff.mp eq
  obtain ⟨t, ht, teq⟩ := marg i
  have v : ∃ a b, ok a ∧ ok b ∧ a i ≠ b i := ⟨s,t,hs,ht,by rwa [teq]⟩
  have tx : t = x := by
    funext j
    by_contra bad
    obtain ⟨u, hu, uj⟩ := marg j
    have neq : t j ≠ u j := by rwa [uj]
    have ij := one i j v ⟨t,u,ht,hu,neq⟩
    subst j
    exact bad teq
  exact tx ▸ ht

/-- All same-parity corrections with fixed exterior are permitted. -/
theorem absorb {I A T : Type} (stars : I → Set A)
    (obs : I → A → T)
    (closed : ∀ i a b, a ∈ stars i → obs i a = obs i b → b ∈ stars i)
    (s : I → A) (hs : ∀ i, s i ∈ stars i) (agrees : (I → A) → Prop)
    (lift : ∃ z, agrees z ∧ ∀ i, obs i (s i) = obs i (z i)) :
    ∃ z, agrees z ∧ ∀ i, z i ∈ stars i := by
  obtain ⟨z, hz, eq⟩ := lift
  exact ⟨z, hz, fun i => closed _ _ _ (hs i) (eq i)⟩

#print axioms independent
#print axioms absorb
end Bridge
