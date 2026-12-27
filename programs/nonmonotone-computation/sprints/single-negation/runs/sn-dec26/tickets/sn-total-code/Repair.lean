import Std

namespace PortRepair

/- Height bounds for either direction of (15). Use the number of present
   bits below, and of absent bits above. -/
variable {X : Type} (step : X → X) (height : X → Nat)

def rounds : Nat → X → X
  | 0, x => x
  | d+1, x => rounds d (step x)

theorem fixes (x : X) (e : step x = x) (d : Nat) : rounds step d x = x := by
  induction d with
  | zero => rfl
  | succ _ ih => rw [rounds,e,ih]

theorem stable (progress : ∀ x, step x = x ∨ height (step x) < height x)
    (d : Nat) (x : X) (bound : height x ≤ d) :
    step (rounds step d x) = rounds step d x := by
  induction d generalizing x with
  | zero =>
    rw [rounds]
    exact (progress x).resolve_right (by omega)
  | succ d ih =>
    rcases progress x with e | less
    · rw [fixes step x e, e]
    rw [rounds]
    exact ih _ (by omega)

variable (sub : X → X → Prop)
theorem preserves (ord : ∀ x y, sub x y → sub (step x) (step y))
    (d : Nat) (x y : X) (h : sub x y) :
    sub (rounds step d x) (rounds step d y) := by
  induction d generalizing x y with
  | zero => exact h
  | succ _ ih => exact ih _ _ (ord x y h)

theorem bounded (refl : ∀ x, sub x x)
    (trans : ∀ x y z, sub x y → sub y z → sub x z)
    (shrinks : ∀ x, sub (step x) x)
    (d : Nat) (x : X) : sub (rounds step d x) x := by
  induction d generalizing x with
  | zero => exact refl x
  | succ _ ih => exact trans _ _ _ (ih (step x)) (shrinks x)

/- (14) from (13). Monotonicity within each side is supplied by the
   branches. The only further obligation is crossing sides. -/
variable (c j : X → Prop) (r : X → X)

theorem valid (side : ∀ x, c (r x) ↔ c x)
    (total : ∀ x y, sub x y → j (r x) → j (r y))
    (same : ∀ x y, sub x y → (c x ↔ c y) → j x → j y)
    (x y : X) (h : sub x y) (lo : sub x (r x)) (hi : sub (r y) y) :
    j x → j y :=
  fun p => same _ _ hi (side y) (total _ _ h (same _ _ lo (side x).symm p))

/- Coordinatewise (15) is the lower value on low words and upper on high. -/
def blend (l u b : Prop) := l ∨ (b ∧ u)

theorem sides (l z u b : Prop) (low : l → z) (high : z → u) :
    (¬b → (blend l u b ↔ l)) ∧ (b → (blend l u b ↔ u)) := by
  constructor
  · exact fun h => ⟨fun v => v.resolve_right (fun c => h c.1), Or.inl⟩
  · exact fun h => ⟨fun v => v.elim (fun a => high (low a)) And.right,
        fun v => Or.inr ⟨h,v⟩⟩

theorem positive (l l' u u' b b' : Prop) (lo : l → l') (hi : u → u') (h : b → b') :
    blend l u b → blend l' u' b' := by
  rintro (x | ⟨y,z⟩)
  · exact .inl (lo x)
  · exact .inr ⟨h y,hi z⟩

/- (17)-(18). b is the majority side, a and d the given branches,
   l and u an arbitrary ordered completion before clamping. -/
def ans (b a d : Prop) := a ∨ (¬ b ∧ d)
def clamp (a d w : Prop) := a ∨ (d ∧ w)
def first (b a d l : Prop) := blend a (clamp a d l) b
def second (b a d u : Prop) := blend (clamp a d u) d b

theorem realized (b a d l u : Prop) (lu : l → u) :
    ans b (first b a d l) (second b a d u) ↔ clamp a d (ans b l u) := by
  by_cases h : b
  · simp [ans,first,second,blend,clamp,h,or_self_left]
  have hu : l ∨ u ↔ u := ⟨fun p => p.elim lu id,Or.inr⟩
  simp [ans,first,second,blend,clamp,h,hu,or_self_left]

theorem tagsFixed (b a d l u : Prop) (ab : a → d) (lu : l → u)
    (agree : ans b a d ↔ ans b l u) :
    (first b a d l ↔ a) ∧ (second b a d u ↔ d) := by
  by_cases h : b
  · have hl : a ↔ l := by simpa [ans,h] using agree
    by_cases e : a <;> simp_all [first,second,blend,clamp]
  have had : a ∨ d ↔ d := ⟨fun p => p.elim ab id,Or.inr⟩
  have hlu : l ∨ u ↔ u := ⟨fun p => p.elim lu id,Or.inr⟩
  have hd : d ↔ u := by simpa [ans,h,had,hlu] using agree
  by_cases e : d <;> simp_all [first,second,blend,clamp]

/- Check the count margins used by the tripled decoder. γ is the
   number of designated ones. The two branch ports are unconstrained. -/
theorem margin (r t γ : Nat) (even : r%2 = 0 → γ = 2)
    (odd : r%2 ≠ 0 → γ = 0) (cut : t = (r+1)/2) :
    (3*r+2+γ+1)/2 = 3*t+γ := by omega

theorem triples (ones t γ full nonempty : Nat)
    (lower : 3*full+γ ≤ ones) (upper : ones ≤ 3*nonempty+2+γ) :
    (ones < 3*t+γ → full < t) ∧ (3*t+γ ≤ ones → t ≤ nonempty) := by omega

#print axioms stable
#print axioms preserves
#print axioms bounded
#print axioms valid
#print axioms sides
#print axioms positive
#print axioms realized
#print axioms tagsFixed
#print axioms margin
#print axioms triples
end PortRepair
