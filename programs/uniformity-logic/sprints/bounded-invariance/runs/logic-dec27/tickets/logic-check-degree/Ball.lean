import Std

namespace DegreeBall

variable {V W : Type} (E : V → V → Prop) (r : V)

/-- Closed walk balls. A vertex at the outer layer may lose edges when cut. -/
def ball : Nat → V → Prop
  | 0, x => x = r
  | i+1, x => ball i x ∨ ∃ y, E x y ∧ ball i y

theorem mono {i j : Nat} {x : V} (le : i ≤ j) (h : ball E r i x) :
    ball E r j x := by
  induction le with
  | refl => exact h
  | step _ ih => exact Or.inl ih

theorem internal {i : Nat} {x : V} (h : ball E r (i+1) x) :
    x = r ∨ ∃ y, E x y ∧ ball E r i y := by
  induction i with
  | zero => exact h
  | succ i ih =>
    rcases h with near | edge
    · rcases ih near with same | ⟨y,adj,hy⟩
      · exact Or.inl same
      · exact Or.inr ⟨y,adj,Or.inl hy⟩
    · exact Or.inr edge

theorem noNewIsolate (sym : ∀ x y, E x y → E y x)
    (root : ∃ y, E r y) (q : Nat) {x : V} (h : ball E r (q+1) x) :
    ∃ y, E x y ∧ ball E r (q+1) y := by
  rcases internal E r h with e | ⟨y,adj,hy⟩
  · subst x
    obtain ⟨y,adj⟩ := root
    have hr : ball E r q r := mono E r (Nat.zero_le q) (x := r) rfl
    exact ⟨y,adj,Or.inr ⟨r,sym _ _ adj,hr⟩⟩
  · exact ⟨y,adj,Or.inl hy⟩

/-- A copied ball is induced and isolated as a component in the new graph.
    f outside the ball is arbitrary. Injectivity is needed only on the ball. -/
structure Part (H : W → W → Prop) (f : V → W) (R : Nat) : Prop where
  sym : ∀ x y, H x y → H y x
  injective : ∀ x y, ball E r R x → ball E r R y → f x = f y → x = y
  edges : ∀ x y, ball E r R x → ball E r R y → (E x y ↔ H (f x) (f y))
  closed : ∀ x z, ball E r R x → H (f x) z → ∃ y, ball E r R y ∧ f y = z

variable {E r} {H : W → W → Prop} {f : V → W} {R : Nat}

theorem Part.image (h : Part E r H f R) (i : Nat) (le : i ≤ R) (z : W) :
    ball H (f r) i z ↔ ∃ x, ball E r i x ∧ f x = z := by
  induction i generalizing z with
  | zero =>
    constructor
    · intro e
      exact ⟨r,rfl,Eq.symm e⟩
    · rintro ⟨x,hx,eq⟩
      change x = r at hx
      exact eq.symm.trans (congrArg f hx)
  | succ i ih =>
    have lt : i ≤ R := by omega
    constructor
    · rintro (near | ⟨w,adj,near⟩)
      · obtain ⟨x,hx,e⟩ := (ih lt z).mp near
        exact ⟨x,Or.inl hx,e⟩
      · obtain ⟨y,hy,rfl⟩ := (ih lt w).mp near
        have full := mono E r lt hy
        -- Use symmetry explicitly when going out from the copied point.
        have : ∃ x, ball E r R x ∧ f x = z := h.closed y z full (h.sym _ _ adj)
        obtain ⟨x,hx,rfl⟩ := this
        exact ⟨x,Or.inr ⟨y,(h.edges x y hx full).mpr adj,hy⟩,rfl⟩
    · rintro ⟨x,hx,rfl⟩
      have full := mono E r le hx
      rcases hx with near | ⟨y,adj,hy⟩
      · exact Or.inl ((ih lt _).mpr ⟨x,near,rfl⟩)
      · exact Or.inr ⟨f y,(h.edges x y full (mono E r lt hy)).mp adj,
          (ih lt _).mpr ⟨y,hy,rfl⟩⟩

theorem Part.layer (h : Part E r H f R) {i : Nat} (le : i ≤ R) {x : V}
    (hx : ball E r R x) : ball E r i x ↔ ball H (f r) i (f x) := by
  rw [h.image i le]
  constructor
  · exact fun a => ⟨x,a,rfl⟩
  · rintro ⟨y,hy,e⟩
    exact h.injective _ _ (mono E r le hy) hx e ▸ hy

theorem Part.live (h : Part E r H f (R+1)) (sym : ∀ x y, E x y → E y x)
    (root : ∃ y, E r y) {x : V} (hx : ball E r (R+1) x) :
    ∃ w, H (f x) w := by
  obtain ⟨y,adj,hy⟩ := noNewIsolate E r sym root _ hx
  exact ⟨f y,(h.edges _ _ hx hy).mp adj⟩

#print axioms noNewIsolate
#print axioms Part.image
#print axioms Part.layer
#print axioms Part.live
end DegreeBall
