import Std

/-! Local implications used by the clip construction and extraction.
The hypotheses on counts and enabled tests are proved for the raw circuit
in lift.md. This file does not construct or cost the circuits. -/

namespace ClipBallot

/-- In the absence of the early overrides, a high word accepting via
one type enables at least one pair test. Every purported decoded upper
bound on this type must itself accept. -/
theorem highOverride {α : Type} [LE α] (f : α → Prop)
    (mono : ∀ x y, x ≤ y → f x → f y)
    (a d : α) (sub : a ≤ d) (k p total used rest width : Nat) (V : Prop)
    (fa : f a) (high : k * p ≤ total)
    (starts : f a → k ≤ used)
    (alone : f d → p ≤ width → V)
    (simple : ¬ V → used ≤ k * width ∧ total = used + rest)
    (checked : ¬ V → k ≤ used → k ≤ rest → ∃ v, d ≤ v ∧ ¬ f v) :
    V := by
  apply Classical.byContradiction
  intro off
  have fd := mono a d sub fa
  have few : width + 1 ≤ p := by
    have h : ¬ p ≤ width := fun e => off (alone fd e)
    omega
  have cap := Nat.mul_le_mul_left k few
  rw [Nat.mul_add, Nat.mul_one] at cap
  obtain ⟨small, split⟩ := simple off
  have enough : k ≤ rest := by omega
  obtain ⟨v, hv, bad⟩ := checked off (starts fa) enough
  exact bad (mono d v hv fd)

/-- All columns of a set coordinate are occupied. The high case uses
highOverride for each type. The source bit is defined by (15). -/
theorem clips {I : Type} (k p total : Nat) (width : I → Nat)
    (accept : I → Prop) (V : Prop)
    (replicas : ∀ i, k * width i ≤ total)
    (covered : ∀ i, accept i → k * p ≤ total → V) :
    let H := k * p ≤ total
    let g := (∃ i, accept i) ∨ (H ∧ V)
    let L := (∃ i, accept i ∨ p ≤ width i) ∨ H
    let U := H ∧ V
    (L ↔ g ∨ H) ∧ (U ↔ g ∧ H) ∧ (g ↔ U ∨ (L ∧ ¬ H)) := by
  intro H g L U
  have lower : L ↔ g ∨ H := by
    constructor
    · rintro (⟨i, fa | hp⟩ | hi)
      · exact Or.inl (Or.inl ⟨i, fa⟩)
      · exact Or.inr (Nat.le_trans (Nat.mul_le_mul_left k hp) (replicas i))
      · exact Or.inr hi
    · rintro ((⟨i, fa⟩ | ⟨hi, _⟩) | hi)
      · exact Or.inl ⟨i, Or.inl fa⟩
      · exact Or.inr hi
      · exact Or.inr hi
  have upper : U ↔ g ∧ H := by
    constructor
    · exact fun h => ⟨Or.inr h, h.1⟩
    · rintro ⟨⟨i, fa⟩ | h, hi⟩
      · exact ⟨hi, covered i fa hi⟩
      · exact h
  refine ⟨lower, upper, ?_⟩
  rw [upper, lower]
  by_cases h : H <;> simp [h]

abbrev Word (I : Type) := I → Bool

def addBits {I : Type} (x y : Word I) : Word I := fun i => x i ^^ y i

/-- The two recovered vectors add to the exact pair of payloads. -/
theorem pairValue {I Cell : Type} {Letter : Type}
    (encode : Word I → Cell → Letter)
    (left right : (Cell → Letter) → Word I)
    (goodL : ∀ x, left (encode x) = x) (goodR : ∀ x, right (encode x) = x)
    (r message : Word I) :
    addBits (left (encode r)) (right (encode (addBits r message))) = message := by
  rw [goodL, goodR]
  funext i
  simp only [addBits]
  cases r i <;> cases message i <;> rfl

/-- Index by the distinct incident edges of a fixed independent set.
A zero offset represents a first port, the concatenation a second port.
At each fixed vector of payloads this is a bijection of the product space. -/
theorem uniformTranslation {Edge I : Type} (offset : Edge → Word I) :
    let move := fun r : Edge → Word I => fun e => addBits (r e) (offset e)
    (∀ r, move (move r) = r) ∧
    (∀ y, ∃ r, move r = y ∧ ∀ s, move s = y → s = r) := by
  intro move
  have inv : ∀ r, move (move r) = r := by
    intro r
    funext e i
    simp only [move, addBits]
    cases r e i <;> cases offset e i <;> rfl
  refine ⟨inv, fun y => ⟨move y, inv y, ?_⟩⟩
  intro s hs
  rw [← hs, inv]

/-- A diagonal with a monotone transcript over a successful prefix.
Passing the odd cut at a rejection forces the next even cut. -/
theorem fresh {α : Type} (i : Nat) (w : α → Nat) (out f : α → Bool)
    (prefixBound : ∀ x, i ≤ w x) (diagonal : ∀ x, out x = f x) :
    let pass := fun x => 2 * i + 1 ≤ 2 * w x + (out x).toNat
    (∀ x, f x = true → pass x) ∧ (∀ x, f x = false → pass x → i + 1 ≤ w x) := by
  intro pass
  constructor
  · intro x h
    unfold pass
    rw [diagonal, h]
    have := prefixBound x
    change 2 * i + 1 ≤ 2 * w x + 1
    omega
  · intro x h ok
    unfold pass at ok
    rw [diagonal, h] at ok
    change 2 * i + 1 ≤ 2 * w x + 0 at ok
    omega

/-- A common high rejecting neighbor for each high rejection of the
old bit suffices to extract that bit from any two-word test (2). -/
theorem testRestriction {α β : Type}
    (f H : α → Prop) (F G : β → Prop) (join : β → β → β)
    (P : β → β → Prop) (proj : α → β) (z : β)
    (hz : G z) (copy : ∀ x, F (proj x) ↔ f x)
    (guard : ∀ x, G (proj x) ↔ H x)
    (hit : ∀ a c, F a → G c → P a c)
    (avoid : ∀ a b c, G a → G b → G c → ¬ F (join a b) → ¬ F (join c b) → ¬ P a c)
    (common : ∀ x, H x → ¬ f x →
      ∃ y, G y ∧ ¬ F (join (proj x) y) ∧ ¬ F (join z y)) :
    ∀ x, f x ↔ (f x ∨ H x) ∧ P (proj x) z := by
  intro x
  constructor
  · exact fun hx => ⟨Or.inl hx, hit _ _ ((copy x).mpr hx) hz⟩
  · rintro ⟨hx | hh, ok⟩
    · exact hx
    · apply Classical.byContradiction
      intro bad
      obtain ⟨y, hy, hxy, hzy⟩ := common x hh bad
      exact avoid _ _ _ ((guard x).mpr hh) hy hz hxy hzy ok

#print axioms testRestriction
#print axioms highOverride
#print axioms clips
#print axioms pairValue
#print axioms uniformTranslation
#print axioms fresh

end ClipBallot
