import Std

namespace Raw

/- In (1), 'oldJoin' and 'maskedJoin' are evaluations of A on
   the original and masked joins. 'override' includes the new join. -/
theorem masked (left right oldJoin maskedJoin override a tag f : Prop)
    (small : maskedJoin → oldJoin) (zero : maskedJoin → left ∨ right)
    (covered : left ∨ right → oldJoin → override)
    (color : left ∨ right → tag → override) :
    (override ∨ a ∨ (left ∧ right) ∧ (f ∨ tag)) ↔
    (override ∨ a ∨ maskedJoin ∨ (left ∧ right) ∧ f) := by
  constructor
  · rintro (u | h | ⟨both, yes | high⟩)
    · exact .inl u
    · exact .inr (.inl h)
    · exact .inr (.inr (.inr ⟨both, yes⟩))
    · exact .inl (color (.inl both.1) high)
  · rintro (u | h | lower | ⟨both, yes⟩)
    · exact .inl u
    · exact .inr (.inl h)
    · exact .inl (covered (zero lower) (small lower))
    · exact .inr (.inr ⟨both, .inl yes⟩)

variable {I : Type}

/-- Formula (9) as a pointwise dichotomy, including a separate override. -/
theorem flags {A B G f : Prop} (lo : A → f) (hi : f → B)
    (seed : B → ¬G → f)
    (J C : I → Prop) (good : ∀ i, J i → f)
    (cover : ∀ i, f → ¬A → ¬J i → C i)
    (avoid : ¬f → G → ¬∀ i, C i) :
    f ↔ A ∨ (∃ i, J i) ∨ (B ∧ ∀ i, C i) := by
  constructor
  · intro yes
    by_cases l : A
    · exact .inl l
    by_cases j : ∃ i, J i
    · exact .inr (.inl j)
    exact .inr (.inr ⟨hi yes,fun i => cover i yes l (fun b => j ⟨i,b⟩)⟩)
  · rintro (a | ⟨i,b⟩ | ⟨b,all⟩)
    · exact lo a
    · exact good i b
    · by_cases g : G
      · exact Classical.byContradiction (fun no => avoid no g all)
      exact seed b g

/-- Each vertex in slot i has either no tags or unit i and row i. -/
abbrev Mask (I : Type) := I → Prop
def Sup (D C : Mask I) := ∀ i, D i → C i
def plus (D : Mask I) (w : I) : Mask I := fun i => i = w ∨ D i
def unitTag (D : Mask I) (i k : I) := D i ∧ i = k
def rowTag (apart : I → I → Prop) (D : Mask I) (i k : I) :=
  D i ∧ apart i k
def joinHit (R : I → I → Prop) (D : Mask I) (i j : I) :=
  ∃ k, (unitTag D i k ∨ unitTag D j k) ∧ (rowTag R D i k ∨ rowTag R D j k)
def meetHit (R : I → I → Prop) (D : Mask I) (i j w : I) :=
  ∃ k, unitTag (plus D w) w k ∧ rowTag R D i k ∧ rowTag R D j k

variable {apart : I → I → Prop}
theorem oldJoinSafe (symm : ∀ i j, apart i j → apart j i)
    (irr : ∀ i, ¬apart i i) (D : Mask I) {i j : I} (cross : ¬apart i j) :
    ¬ joinHit apart D i j := by
  rintro ⟨k, (⟨_,rfl⟩ | ⟨_,rfl⟩), (⟨_,h⟩ | ⟨_,h⟩)⟩
  · exact irr _ h
  · exact cross (symm _ _ h)
  · exact cross h
  · exact irr _ h

theorem newMeetHits (symm : ∀ i j, apart i j → apart j i)
    {D : Mask I} {w : I} (free : ∀ i, D i → apart w i)
    (i j : I) (left : D i) (right : D j) : meetHit apart D i j w :=
  ⟨w,⟨.inl rfl,rfl⟩,⟨left,symm _ _ (free i left)⟩,⟨right,symm _ _ (free j right)⟩⟩

/-- Abstract the global flags and rank *after* raw projection.
    Every possible old high guard has two selected endpoints. -/
structure Data (R : I → I → Prop) (M : Nat) where
  W : Mask I → Nat
  cap : ∀ D, W D ≤ M
  mono : ∀ D C, Sup D C → W D ≤ W C
  flag : Mask I → I → Prop
  keep : ∀ D i, D i → flag D i
  high : Mask I → I → I → Prop
  old : ∀ D i j, high D i j → D i ∧ D j
  rise : ∀ D w, (∀ i, D i → R w i) → flag (plus D w) w →
    (∀ i j, high D i j → meetHit R D i j w) → W D < W (plus D w)

variable {M : Nat}
def insertAll (D : Mask I) (xs : List I) : Mask I := fun i => i ∈ xs ∨ D i

theorem grow (symm : ∀ i j, apart i j → apart j i)
    (s : Data apart M) (D : Mask I) (xs : List I)
    (pw : xs.Pairwise apart) (clean : ∀ w ∈ xs, ∀ i, D i → apart w i) :
    s.W D + xs.length ≤ s.W (insertAll D xs) := by
  induction xs with
  | nil =>
    simp only [List.length_nil,Nat.add_zero]
    exact s.mono _ _ fun _ h => .inr h
  | cons w xs ih =>
    obtain ⟨h,tail⟩ := List.pairwise_cons.mp pw
    have low := ih tail (fun u hu => clean u (List.mem_cons_of_mem w hu))
    have free : ∀ i, insertAll D xs i → apart w i :=
      fun i v => v.elim (h i) (clean w (by simp) i)
    have r := s.rise (insertAll D xs) w free (s.keep _ w (.inl rfl))
      (fun i j g => newMeetHits symm free i j (s.old _ _ _ g).1 (s.old _ _ _ g).2)
    have m := s.mono (plus (insertAll D xs) w) (insertAll D (w::xs)) (by
      intro i hi
      simpa [plus,insertAll,or_assoc] using hi)
    rw [List.length_cons]
    omega

theorem rawCut (symm : ∀ i j, apart i j → apart j i) (s : Data apart M)
    (D : Mask I) (L : Nat) :
    ((∃ xs : List I, xs.Pairwise apart ∧ (∀ i ∈ xs, D i) ∧ L ≤ xs.length) →
      L ≤ s.W D) ∧
    ((∃ xs : List I, xs.Pairwise apart ∧
      (∀ w ∈ xs, ∀ i, D i → apart w i) ∧ M < L + xs.length) → s.W D < L) := by
  constructor
  · rintro ⟨xs,h,p,len⟩
    have a := grow symm s (fun _ => False) xs h (fun _ _ _ z => z.elim)
    have b := s.mono (insertAll (fun _ => False) xs) D
      (fun i hi => hi.elim (p i) False.elim)
    omega
  · rintro ⟨xs,h,p,len⟩
    have a := grow symm s D xs h p
    have b := s.cap (insertAll D xs)
    omega

#print axioms masked
#print axioms flags
#print axioms oldJoinSafe
#print axioms newMeetHits
#print axioms rawCut

end Raw
