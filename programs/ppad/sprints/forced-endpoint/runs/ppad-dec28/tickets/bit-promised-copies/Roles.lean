import Std

/- Two projections of a common colour and the parts of the signed
   rectangle argument that change when mixed completions are free. -/
namespace Promised

abbrev Role := Bool
abbrev Pair := Bool × Bool
abbrev Triple := Bool × Bool × Bool
abbrev Value := Fin 4

def ask (r : Role) (c : Triple) : Pair :=
  (c.1, if r then c.2.2 else c.2.1)

theorem both (a b : Triple) (h : ∀ r, ask r a = ask r b) : a = b := by
  have h0 := h false
  have h1 := h true
  simp [ask] at h0 h1
  exact Prod.ext h0.1 (Prod.ext h0.2 h1.2)

section Approximation
variable {X : Type}
abbrev Tests (X : Type) := Value → Role → Pair → X → Bool

/-- The list entry for a value does not use the actual filter function. -/
def entry (g : Tests X) (x : X) (a : Value) (c : Triple) :=
  ∀ r d, g a r d x = decide (d = ask r c)

theorem unique {g : Tests X} {x : X} {a : Value} {c c' : Triple}
    (one : entry g x a c) (two : entry g x a c') : c = c' := by
  apply both
  intro r
  have h := two r (ask r c)
  rw [one r (ask r c)] at h
  simpa using h

def wrong (g : Tests X) (h : X → Value) (t : X → Triple)
    (a : Value) (r : Role) (d : Pair) (x : X) :=
  h x = a ∧ g a r d x ≠ decide (d = ask r (t x))

theorem miss (g : Tests X) (h : X → Value) (t : X → Triple) (x : X)
    (absent : ¬∃ a, entry g x a (t x)) :
    ∃ a r d, wrong g h t a r d x := by
  apply Classical.byContradiction
  intro none
  apply absent
  refine ⟨h x, ?_⟩
  intro r d
  apply Classical.byContradiction
  intro err
  exact none ⟨h x, r, d, rfl, err⟩
end Approximation

section Slice
variable {I Cell : Type}

/-- A witness is forbidden to accept a disagreement confined to one
    role. There is no constraint on simultaneous errors in both roles. -/
def Sound (role : I → Role) (label : I → Cell → Triple) (d : I → Pair)
    (accept : (I → Cell) → Prop) :=
  ∀ x, accept x → ∀ r,
    (∀ i, role i ≠ r → ask (role i) (label i (x i)) = d i) →
      ∀ i, ask (role i) (label i (x i)) = d i

/-- On a fixed outside assignment from a true hit, every accepted
    point in a one-role slice has all its demands correct. -/
theorem restrict {role : I → Role} {label : I → Cell → Triple}
    {d : I → Pair} {accept : (I → Cell) → Prop}
    (ok : Sound role label d accept) (J : I → Prop) (r : Role)
    (same : ∀ i, J i → role i = r)
    (seed x : I → Cell)
    (outside : ∀ i, ¬J i → ask (role i) (label i (seed i)) = d i)
    (fixed : ∀ i, ¬J i → x i = seed i)
    (acc : accept x) : ∀ i, ask (role i) (label i (x i)) = d i := by
  apply ok x acc r
  intro i hi
  have h : ¬J i := fun hj => hi (same i hj)
  rw [fixed i h]
  exact outside i h
end Slice

theorem retain (t aligned marked pins a b : Nat)
    (h1 : t ≤ 4 * aligned) (h2 : aligned ≤ 1024 * marked)
    (h3 : 8192 * pins ≤ t) (h4 : marked ≤ a + b + pins) :
    t ≤ 16384 * a ∨ t ≤ 16384 * b := by
  omega

#print axioms both
#print axioms unique
#print axioms miss
#print axioms restrict
#print axioms retain
end Promised
