/- Exactness of the intersection in the compressed merge.
   Apply once for each desired parent label and each output bit. -/
namespace Merge

variable {X Y I J A B : Type}

def bucket (s : X → Prop) (f : X → A) (a : A) (x : X) : Prop := s x ∧ f x = a

def separates (s : X → Prop) (f : X → A) : Prop :=
  ∀ x y, s x → s y → f x = f y → x = y

def digit (r : X → Prop) (coord : X → J → Bool) (j : J) (v : Bool) : Prop :=
  ∃ x, r x ∧ coord x j = v

theorem exact_digit (s : X → Prop) (f : X → A) (good : separates s f)
    (x : X) (hx : s x) (coord : X → J → Bool) (j : J) (v : Bool) :
    digit (bucket s f (f x)) coord j v ↔ coord x j = v := by
  constructor
  · rintro ⟨y, ⟨hy, e⟩, h⟩
    exact (good y x hy hx e) ▸ h
  · intro h
    exact ⟨x, ⟨hx, rfl⟩, h⟩

/-- eval tests one parent claim on two bucket summaries. It has no
    false negatives and is exact on occupied singleton buckets. -/
theorem intersection (s : X → Prop) (t : Y → Prop) (f : I → X → A) (g : I → Y → B)
    (goal : X → Y → Prop) (eval : I → A → B → Prop)
    (safe : ∀ i x y, s x → t y → goal x y → eval i (f i x) (g i y))
    (occupied : ∀ i a b, eval i a b → (∃ x, bucket s (f i) a x) ∧
                                     (∃ y, bucket t (g i) b y))
    (unit : ∀ i x y, s x → t y →
      (∀ u, bucket s (f i) (f i x) u → u = x) →
      (∀ v, bucket t (g i) (g i y) v → v = y) →
      eval i (f i x) (g i y) → goal x y)
    (someGood : ∃ i, separates s (f i) ∧ separates t (g i)) :
    (∀ i, ∃ a b, eval i a b) ↔ ∃ x y, s x ∧ t y ∧ goal x y := by
  constructor
  · intro all
    obtain ⟨i, hf, hg⟩ := someGood
    obtain ⟨a,b,e⟩ := all i
    obtain ⟨⟨x,hx,rfl⟩,⟨y,hy,rfl⟩⟩ := occupied i a b e
    exact ⟨x,y,hx,hy,unit i x y hx hy (fun u h => hf u x h.1 hx h.2)
      (fun v h => hg v y h.1 hy h.2) e⟩
  · rintro ⟨x,y,hx,hy,h⟩ i
    exact ⟨_,_,safe i x y hx hy h⟩

theorem clipped (n m i j : Nat) (step : n < m) (bit : j ≤ 1) :
    n + j ≤ m + i := by omega

#print axioms exact_digit
#print axioms intersection
#print axioms clipped
end Merge
