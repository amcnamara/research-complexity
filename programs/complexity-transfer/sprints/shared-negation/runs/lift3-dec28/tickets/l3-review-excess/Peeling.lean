import Mathlib.Data.Nat.Basic

/-! Positive iteration on the short-move graph. The predicates for the
fixed incidences are constants. The variable observations in the circuit
are ground reachability and offers, never absence of a path or a site. -/
namespace ExcessCheck

variable {V I : Type*}

def keep (ground : V → Prop) (incident : V → I → Prop)
    (offer : V → I → (V → Prop) → Prop) : ℕ → V → Prop
  | 0, _ => True
  | n+1, i => ground i ∨ ∀ v, incident i v →
      ∃ S, offer i v S ∧ ∀ j, S j → keep ground incident offer n j

def hop (A : V → V → Prop) : ℕ → V → V → Prop
  | 0, i, j => i = j
  | n+1, i, j => i = j ∨ ∃ k, A i k ∧ hop A n k j

/-- At any stage, adding observations can only keep more coordinates. -/
theorem increasing {g g' : V → Prop} {p p' : V → I → (V → Prop) → Prop}
    (inc : V → I → Prop) (gg : ∀ i, g i → g' i)
    (pp : ∀ i v S, p i v S → p' i v S) (n : ℕ) (i : V) :
    keep g inc p n i → keep g' inc p' n i := by
  induction n generalizing i with
  | zero => exact fun _ => True.intro
  | succ n ih =>
    rw [keep, keep]
    rintro (hi|hi)
    · exact Or.inl (gg i hi)
    right
    intro v hv
    obtain ⟨S,hS,h⟩ := hi v hv
    exact ⟨S, pp i v S hS, fun j hj => ih j (h j hj)⟩

/-- At an ungrounded coordinate every ordinary incidence offers its
unique neighborhood. An exceptional incidence offers nothing. This
gives the exact meaning at every iteration, even on mixed components. -/
theorem touched (g : V → Prop) (inc : V → I → Prop)
    (p : V → I → (V → Prop) → Prop) (ordinary : I → Prop)
    (near : V → I → V → Prop) (A : V → V → Prop)
    (offers : ∀ i, ¬g i → ∀ v, inc i v → ∀ S, p i v S ↔ ordinary v ∧ S = near i v)
    (adj : ∀ i j, A i j ↔ ∃ v, inc i v ∧ near i v j)
    (closed : ∀ i j, ¬g i → A i j → ¬g j)
    (n : ℕ) (i : V) (ungrounded : ¬g i) :
    keep g inc p (n+1) i ↔
      ∀ j, hop A n i j → ∀ v, inc j v → ordinary v := by
  have step (m : ℕ) (u : V) (h : ¬g u) :
      keep g inc p (m+1) u ↔
        (∀ v, inc u v → ordinary v) ∧ (∀ k, A u k → keep g inc p m k) := by
    rw [keep, or_iff_right h]
    constructor
    · intro all
      constructor
      · intro v hv
        obtain ⟨S,hs,_⟩ := all v hv
        exact ((offers u h v hv S).mp hs).1
      · intro k hk
        obtain ⟨v,hv,nearby⟩ := (adj u k).mp hk
        obtain ⟨S,hs,live⟩ := all v hv
        rw [((offers u h v hv S).mp hs).2] at live
        exact live k nearby
    · rintro ⟨ok,after⟩ v hv
      exact ⟨near u v, (offers u h v hv _).mpr ⟨ok v hv, rfl⟩,
        fun k hk => after k ((adj u k).mpr ⟨v,hv,hk⟩)⟩
  induction n generalizing i with
  | zero =>
    rw [step 0 i ungrounded]
    simp [hop, keep]
  | succ n ih =>
    rw [step (n+1) i ungrounded]
    constructor
    · rintro ⟨ok,after⟩ j hpath
      rw [hop] at hpath
      rcases hpath with rfl|⟨k,hk,rest⟩
      · exact ok
      · exact (ih k (closed i k ungrounded hk)).mp (after k hk) j rest
    · intro all
      constructor
      · exact all i (by rw [hop]; exact Or.inl rfl)
      · intro k hk
        apply (ih k (closed i k ungrounded hk)).mpr
        intro j hp
        exact all j (by rw [hop]; exact Or.inr ⟨k,hk,hp⟩)

#print axioms increasing
#print axioms touched
end ExcessCheck
