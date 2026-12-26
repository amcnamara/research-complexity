import Std

namespace HallTails

variable {I J A B : Type}

-- All exterior cells except an outside matching are present.
def pad (x : I → J → Prop) (sigma : A → B) : (I ⊕ A) → (J ⊕ B) → Prop
  | .inl i, .inl j => x i j
  | .inr a, .inr b => sigma a ≠ b
  | _, _ => True

theorem rectangle (U : I → Prop) (V : J → Prop) (R : A → Prop) (C : B → Prop)
    (sigma : A → B) (orient : ∀ a, R a → ¬ C (sigma a))
    (s : I ⊕ A) (t : J ⊕ B) (hs : Sum.elim U R s) (ht : Sum.elim V C t) :
    pad (fun i j => U i ∧ V j) sigma s t := by
  cases s <;> cases t
  · exact ⟨hs, ht⟩
  · trivial
  · trivial
  · intro eq
    exact orient _ hs (eq.symm ▸ ht)

theorem complement (pi : I → J) (sigma : A → B) (s : I ⊕ A) (t : J ⊕ B) :
    pad (fun i j => pi i ≠ j) sigma s t ↔ Sum.map pi sigma s ≠ t := by
  cases s <;> cases t <;> simp [pad]

-- The tripled circuit just repeats the input on each three-by-three block.
theorem clones (pi : I → J) (tau : Fin 3 → Fin 3) (sigma : A → B)
    (s : (I × Fin 3) ⊕ A) (t : (J × Fin 3) ⊕ B)
    (cell : pad (fun i j => pi i.1 ≠ j.1) sigma s t) :
    Sum.map (Prod.map pi tau) sigma s ≠ t := by
  intro eq
  subst t
  cases s with
  | inl i => exact cell rfl
  | inr a => exact cell rfl

def next (i : Fin 3) : Fin 3 := ⟨(i.val+1)%3, by omega⟩

theorem cycle : ∀ i : Fin 3, next i ≠ i ∧ next (next (next i)) = i := by decide

theorem tripleSizes (h l : Nat) (large : 12 ≤ h) (choice : l = (h+1)/3) :
    let s := h+1-3*l
    0 < l ∧ h ≤ 4*l ∧ s ≤ 2 ∧
    3*(2*l-1) + 2*s = 2*h-1 ∧ 3*l+s = h+1 := by
  dsimp
  omega

#print axioms rectangle
#print axioms complement
#print axioms clones
#print axioms cycle
#print axioms tripleSizes
end HallTails
