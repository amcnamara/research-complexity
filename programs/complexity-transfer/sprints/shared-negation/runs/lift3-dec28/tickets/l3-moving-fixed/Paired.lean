import Mathlib.Data.Set.Lattice
import Mathlib.Data.Nat.Basic

namespace Paired

/-- Each terminal can ground on its own. An odd wire between them
therefore realizes the disjunction of the abilities to lift. -/
theorem linked (left right : Bool → Prop)
    (l : left false) (r : right false) :
    (∃ x y, left x ∧ right y ∧ (x ^^ y) = true) ↔ left true ∨ right true := by
  constructor
  · rintro ⟨x,y,h,g,e⟩
    cases x <;> cases y <;> simp_all
  · rintro (h|h)
    · exact ⟨true, false, h, r, rfl⟩
    · exact ⟨false, true, l, h, rfl⟩

/-- Conditioning on a pair is sufficient even if the identity
of the only two varying requests is not known to the observer. -/
theorem two {I X : Type} (ok : (I → X) → Prop)
    (i j : I)
    (fixed : ∀ s t, ok s → ok t → ∀ k, k ≠ i → k ≠ j → s k = t k)
    (x : I → X) (joint : ∃ s, ok s ∧ s i = x i ∧ s j = x j)
    (singles : ∀ k, ∃ t, ok t ∧ t k = x k) : ok x := by
  obtain ⟨s,hs,hi,hj⟩ := joint
  have sx : s = x := by
    funext k
    by_cases ki : k = i
    · exact ki.symm ▸ hi
    by_cases kj : k = j
    · exact kj.symm ▸ hj
    obtain ⟨t,ht,hk⟩ := singles k
    exact (fixed s t hs ht k ki kj).trans hk
  exact sx ▸ hs

/-- A represented state is fixed by any assignment respecting
the required parity at each traversed edge. -/
inductive Walk {I : Type} (R : I → I → Bool → Prop) : I → I → Bool → Prop
| refl (i) : Walk R i i false
| next {i j k a b} : Walk R i j a → R j k b → Walk R i k (a ^^ b)

theorem consistent {I : Type} {R : I → I → Bool → Prop}
    (f : I → Bool) (sat : ∀ i j b, R i j b → (f i ^^ f j) = b)
    {i j : I} {c : Bool} (path : Walk R i j c) : (f i ^^ f j) = c := by
  induction path with
  | refl => simp
  | @next j k a b _ e ih =>
    rw [← ih, ← sat _ _ _ e]
    cases f i <;> cases f j <;> cases f k <;> rfl

theorem noOdd {I : Type} {R : I → I → Bool → Prop}
    (f : I → Bool) (sat : ∀ i j b, R i j b → (f i ^^ f j) = b)
    (i : I) : ¬ Walk R i i true := by
  intro bad
  have h := consistent f sat bad
  simp at h

#print axioms linked
#print axioms two
#print axioms consistent
#print axioms noOdd
end Paired
