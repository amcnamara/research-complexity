import Std

/- Exact deterministic terminal rules for a full index lift.
   A clause lists its required values for falsification.
   The two directions of an ordinary difference may have different decoders. -/

namespace LiftGame

variable {I M J K : Type} (F : J → I → Bool → Prop)

def violated (a : I → M) (b : I → M → Bool) (c : J) : Prop :=
  ∀ i s, F c i s → b i (a i) = s

def row (c : J) (P : I → M → Prop) (a : I → M) : Prop :=
  ∀ i s, F c i s → P i (a i)

def colZero (c : J) (P : I → M → Prop) (b : I → M → Bool) : Prop :=
  ∀ i s, F c i s → ∀ u, P i u → b i u = s

theorem box_decodes {a : I → M} {b : I → M → Bool} {c : J} {P : I → M → Prop}
    (hr : row F c P a) (hc : colZero F c P b) : violated F a b c :=
  fun i s h => hc i s h (a i) (hr i s h)

theorem singleton_iff (a : I → M) (b : I → M → Bool) (c : J) :
    (row F c (fun i u => u = a i) a ∧ colZero F c (fun i u => u = a i) b) ↔
      violated F a b c := by
  constructor
  · exact fun h => box_decodes F h.1 h.2
  · intro h
    refine ⟨fun _ _ _ => rfl, ?_⟩
    intro i s hi u hu
    change u = a i at hu
    exact hu.symm ▸ h i s hi

/-- Arbitrary row correlations and arbitrary repeated arrivals are allowed. -/
theorem whole_sink (X : (I → M) → Prop) (Y : (I → M → Bool) → Prop) (c : J)
    (h : ∀ a b, X a → Y b → violated F a b c) :
    let P := fun i u => ∃ a, X a ∧ a i = u
    (∀ a, X a → row F c P a) ∧ (∀ b, Y b → colZero F c P b) := by
  refine ⟨fun a ha _ _ _ => ⟨a, ha, rfl⟩, ?_⟩
  intro b hb i s hi u hu
  obtain ⟨a, ha, rfl⟩ := hu
  exact h a b ha hb i s hi

private theorem collision {i j : I} {u v : M} {s t : Bool}
    (h : ∀ b : I → M → Bool, b i u = s ∨ b j v = t) :
    (i, u) = (j, v) := by
  classical
  apply Classical.byContradiction
  intro ne
  specialize h (fun l w => if (l, w) = (j, v) then !t else !s)
  simp [ne] at h

/-- Every ordinary coordinate with a sound answer for *each sign* is row-constant.
    There is no restriction on how either side computes the bit. -/
theorem row_constant (two : ∃ u v : M, u ≠ v)
    (nonempty : ∀ c, ∃ i s, F c i s)
    (p : (I → M) → Prop) (q : (I → M → Bool) → Prop) (cp cm : J)
    (pos : ∀ a b, p a → ¬q b → violated F a b cp)
    (neg : ∀ a b, ¬p a → q b → violated F a b cm)
    (a a' : I → M) (ha : p a) : p a' := by
  classical
  apply Classical.byContradiction
  intro ha'
  obtain ⟨i, s, hi⟩ := nonempty cp
  obtain ⟨j, t, hj⟩ := nonempty cm
  have fixed : ∀ x y, p x → ¬p y → (i, x i) = (j, y j) := by
    intro x y hx hy
    apply collision (s := s) (t := t)
    intro b
    by_cases hb : q b
    · exact Or.inr (neg y b hy hb j t hj)
    · exact Or.inl (pos x b hx hb i s hi)
  have all : ∀ x : I → M, x i = a i := by
    intro x
    by_cases hx : p x
    · exact congrArg Prod.snd ((fixed x a' hx ha').trans (fixed a a' ha ha').symm)
    · have ij : i = j := congrArg Prod.fst (fixed a x ha hx)
      exact (congrArg x ij).trans (congrArg Prod.snd (fixed a x ha hx)).symm
  obtain ⟨u, v, huv⟩ := two
  exact huv ((all (fun _ => u)).trans (all (fun _ => v)).symm)

/-- On one table with both values in every block, *all* coordinates agree.
    This contradicts separation even if the two sign decoders are unrelated. -/
theorem no_ordinary_embedding (two : ∃ u v : M, u ≠ v)
    (nonempty : ∀ c, ∃ i s, F c i s)
    (P : (I → M) → K → Prop) (Q : (I → M → Bool) → K → Prop)
    (cp cm : K → J)
    (pos : ∀ k a b, P a k → ¬Q b k → violated F a b (cp k))
    (neg : ∀ k a b, ¬P a k → Q b k → violated F a b (cm k)) :
    ∃ b, ∀ a k, P a k ↔ Q b k := by
  classical
  obtain ⟨u, v, huv⟩ := two
  let b : I → M → Bool := fun _ w => if w = u then true else false
  have varies (c : J) : ¬ (∀ a, violated F a b c) := by
    intro h
    obtain ⟨i, s, hi⟩ := nonempty c
    have bad := (h (fun _ => u) i s hi).trans (h (fun _ => v) i s hi).symm
    simp [b, Ne.symm huv] at bad
  refine ⟨b, ?_⟩
  intro a k
  have constant := row_constant F ⟨u, v, huv⟩ nonempty
    (fun x => P x k) (fun y => Q y k) (cp k) (cm k) (pos k) (neg k)
  constructor
  · intro ha
    apply Classical.byContradiction
    intro hb
    exact varies (cp k) (fun x => pos k x b (constant a x ha) hb)
  · intro hb
    apply Classical.byContradiction
    intro ha
    exact varies (cm k) (fun x => neg k x b (fun hx => ha (constant x a hx)) hb)

#print axioms box_decodes
#print axioms singleton_iff
#print axioms whole_sink
#print axioms row_constant
#print axioms no_ordinary_embedding

end LiftGame
