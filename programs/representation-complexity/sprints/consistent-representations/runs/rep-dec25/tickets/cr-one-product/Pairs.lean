import Std

/-!
Implications used in pairs.md. Predicates stand for bits. The transcribed
premises express the origin of leaves in the substituted positive producer.
Counting rectangles, assigning table types and constructing the graph remain
hand arguments.
-/

namespace Pairs

variable {I V : Type}

def route (x b : I → Prop) (q : Prop) (i : I) := x i ∨ (q ∧ b i)
def lifted (f : (I → Prop) → Prop) (p q : Prop) (x a b : I → Prop) :=
  ((p ∧ ∀ i, a i) ∨ q) ∧ f (route x b q)

-- In a proof of the separated circuit a selected occurrence produces
-- either x or b (the latter accompanied by q). No other leaf can do so.
theorem before (S x b : I → Prop) (q : Prop)
    (first : ∀ i, x i → S i) (second : ∀ i, b i → S i)
    (used : ∀ i, S i → x i ∨ (q ∧ b i)) :
    route x b q = S := by
  funext i
  exact propext ⟨fun h => h.elim (first i) (fun h' => second i h'.2), used i⟩

-- After identifying marker wires, an independent orientation can compute f.
theorem fixed (f : (I → Prop) → Prop) (x : I → Prop) :
    lifted f True False x (fun _ => True) (fun _ => True) ↔ f x := by
  have h : route x (fun _ => True) False = x := by
    funext i
    simp [route]
  simp [lifted, h]

-- On a conflict, vary the entire common bank, fixing original inputs to zero.
theorem edge (f : (I → Prop) → Prop) (p : Prop) (a : I → Prop) :
    lifted f p True (fun _ => False) a a ↔ f a := by
  have h : route (fun _ => False) a True = a := by
    funext i
    simp [route]
  simp [lifted, h]

-- The bank must be present at any true word without a conflict.
theorem need (f : (I → Prop) → Prop) (p : Prop) (x a : I → Prop)
    (h : lifted f p False x a a) : p ∧ ∀ i, a i := h.1.resolve_right id

-- It suffices to remember the inside labels, even with overlap.
theorem splice (inside other context : I → Prop)
    (same : inside = other) (occ : ∀ i, other i ∨ context i) :
    ∀ i, inside i ∨ context i := same.symm ▸ occ

-- With every marker and both conflict endpoints, monotonicity forces
-- the arbitrary new guard high if the small edge test gave a high value.
theorem forced (guard : (I → Prop) → (I → Prop) → (V → Prop) → (V → Prop) → Prop)
    (mono : ∀ x a o z x' a' o' z',
      (∀ i, x i → x' i) → (∀ i, a i → a' i) →
      (∀ i, o i → o' i) → (∀ i, z i → z' i) →
      guard x a o z → guard x' a' o' z')
    (x a : I → Prop) (o z : V → Prop) (u v : V)
    (test : guard (fun _ => False) (fun _ => True)
      (fun i => i = u ∨ i = v) (fun _ => False))
    (allM : ∀ i, a i) (left : o u) (right : o v) :
    guard x a o z := by
  apply mono _ _ _ _ x a o z _ _ _ _ test
  · exact fun _ h => h.elim
  · exact fun i _ => allM i
  · rintro i (rfl | rfl)
    · exact left
    · exact right
  · exact fun _ h => h.elim

#print axioms before
#print axioms fixed
#print axioms edge
#print axioms need
#print axioms splice
#print axioms forced

end Pairs
