import Std

/- The deterministic reconstruction in (24), including a fresh
   restriction with new variable type X and original input type Y. -/
namespace WeightHulls

variable {X Y : Type}

def Up (r : X → X → Prop) (f : X → Prop) (x : X) :=
  ∃ u, r u x ∧ f u

def Down (r : X → X → Prop) (f : X → Prop) (x : X) :=
  ∀ u, r x u → f u

def Step (r : X → X → Prop) (a b : Bool × X) :=
  (a.1 = false ∨ b.1 = true) ∧ r a.2 b.2

/-- The remaining coordinates at a query are indexed by X.
    The two children have functions f false and f true. -/
theorem upGate (r : X → X → Prop) (f : Bool → X → Prop) (b : Bool) (x : X) :
    Up (Step r) (fun a => f a.1 a.2) (b, x) ↔
      Up r (f false) x ∨ (b = true ∧ Up r (f true) x) := by
  constructor
  · rintro ⟨⟨i, u⟩, ⟨hb, hu⟩, ok⟩
    cases i
    · exact .inl ⟨u, hu, ok⟩
    · exact .inr ⟨hb.resolve_left (by simp), u, hu, ok⟩
  · rintro (⟨u, hu, ok⟩ | ⟨hb, u, hu, ok⟩)
    · exact ⟨(false, u), ⟨.inl rfl, hu⟩, ok⟩
    · exact ⟨(true, u), ⟨.inr hb, hu⟩, ok⟩

theorem downGate (r : X → X → Prop) (f : Bool → X → Prop) (b : Bool) (x : X) :
    Down (Step r) (fun a => f a.1 a.2) (b, x) ↔
      Down r (f true) x ∧ (b = true ∨ Down r (f false) x) := by
  constructor
  · intro H
    refine ⟨fun u hu => H (true, u) ⟨.inr rfl, hu⟩, ?_⟩
    cases b
    · exact .inr (fun u hu => H (false, u) ⟨.inl rfl, hu⟩)
    · exact .inl rfl
  · rintro ⟨hi, hb⟩ ⟨i, u⟩ ⟨h, hu⟩
    cases i
    · have low : b = false := h.resolve_right (by simp)
      exact (hb.resolve_left (by simp [low])) u hu
    · exact hi u hu

/-- The image of a positive restriction need not contain all the
    comparable points. One-sided correctness suffices. -/
theorem upAfter {r : X → X → Prop} {s : Y → Y → Prop}
    (refl : ∀ x, r x x) (p : X → Y) (positive : ∀ x y, r x y → s (p x) (p y))
    (q yes no : Y → Prop)
    (good : ∀ y, yes y → q y) (bad : ∀ z u, no z → s u z → ¬ q u)
    (x : X) :
    (yes (p x) → Up r (q ∘ p) x) ∧ (no (p x) → ¬ Up r (q ∘ p) x) := by
  refine ⟨fun ok => ⟨x, refl x, good _ ok⟩, ?_⟩
  rintro hz ⟨u, hu, hq⟩
  exact bad _ _ hz (positive _ _ hu) hq

theorem downAfter {r : X → X → Prop} {s : Y → Y → Prop}
    (refl : ∀ x, r x x) (p : X → Y) (positive : ∀ x y, r x y → s (p x) (p y))
    (q yes no : Y → Prop)
    (good : ∀ y u, yes y → s y u → q u) (bad : ∀ z, no z → ¬ q z)
    (x : X) :
    (yes (p x) → Down r (q ∘ p) x) ∧ (no (p x) → ¬ Down r (q ∘ p) x) := by
  exact ⟨fun ok u hu => good _ _ ok (positive _ _ hu),
    fun hz hq => bad _ hz (hq x (refl x))⟩

/-- d blocks queried, k untouched. The premise is the injection count
    at a single stopping length d. The conclusion compares counts,
    before summing over possible overshoots. -/
theorem balancedCount (d k a B w t : Nat)
    (count : t * 2^k ≤ (2*B)^(d+k) * (4*w)^d * a^k) :
    t * a^d ≤ (a*B)^(d+k) * (8*w)^d := by
  apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := k) (by decide : 0 < 2))
  calc
    t * a^d * 2^k = t * 2^k * a^d := by ac_rfl
    _ ≤ (2*B)^(d+k) * (4*w)^d * a^k * a^d := Nat.mul_le_mul_right _ count
    _ = (a*B)^(d+k) * (8*w)^d * 2^k := by
      rw [show (8 : Nat) = 2*4 by decide]
      simp only [Nat.mul_pow, Nat.pow_add]
      ac_rfl

#print axioms upGate
#print axioms downGate
#print axioms upAfter
#print axioms downAfter
#print axioms balancedCount
end WeightHulls
