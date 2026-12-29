import Std

/-! Local soundness of the auxiliary fields in two.md.
All equations refer to pre-conjugation coordinates. -/
namespace CrossingSlots

abbrev Triple := Bool × Bool × Bool

def step (e : Bool) (z : Triple) : Triple :=
  (e, z.1 && !z.2.2, z.2.1)

theorem guarded (e f : Bool) (s t : Triple) :
    (step e s = t ∧ step f t = s) ↔
      e = false ∧ f = false ∧ s = (false, false, false) ∧ t = (false, false, false) := by
  rcases s with ⟨a,b,c⟩
  rcases t with ⟨u,v,w⟩
  revert e f a b c u v w
  decide

-- One bit of the program word. The head marker signals the arrival from U.
def memory (data marker tail head : Bool) :=
  head = data ∧ tail = (head && !marker)

theorem load (data marker tail head : Bool) :
    memory data marker tail head ↔
      head = data ∧ tail = (if marker then false else data) := by
  unfold memory
  revert data marker tail head
  decide

-- At an active interior slot the unshifted full input bit is c.
-- Two binary tests reject stored q of the wrong colour.
def allowed (c rail q : Bool) :=
  (c && !q) = false ∧ (rail && q) = false

theorem anchor (c q : Bool) : allowed c (!c) q ↔ q = c := by
  unfold allowed
  revert c q
  decide

-- Check one actual edge after its corresponding full inputs have been forced.
-- At least one of its two colours is tested at an interior slot or U.
theorem edge (testX testY c d x y : Bool) (hit : testX = true ∨ testY = true) :
    ((testX = true → allowed c (!c) x) ∧ (testY = true → allowed d (!d) y) ∧
      y = (x ^^ (c ^^ d)) ∧ x = (y ^^ (c ^^ d))) ↔ x = c ∧ y = d := by
  unfold allowed
  revert testX testY c d x y
  decide

-- Exceptional P update of the first M slot. Using activity instead of
-- incoming here would make the backward proposal from C(O) nonzero.
theorem reset (incoming c : Bool) :
    ((incoming && !c) = true ↔ incoming = true ∧ c = false) ∧
    (incoming = false → (incoming && !c) = false) := by
  revert incoming c
  decide

/- Simultaneous re-evaluation with arbitrary external data but an actual
   common program. All variable gates take that program as a parameter.
   Cutoffs use 0 for an empty register and 1 for the primary layer. -/
structure Circuit (I T : Type) where
  level : I → Nat
  positive : ∀ i, 0 < level i
  realBit : T → I → Bool
  gate : T → (I → Bool) → I → Bool
  correct : ∀ t x i, 1 < level i →
    (∀ j, level j < level i → x j = realBit t j) → gate t x i = realBit t i

namespace Circuit
variable {I T : Type} (c : Circuit I T)

def primary (t : T) (a : I → Bool) (n : Nat) :=
  ∀ i, c.level i ≤ n → c.level i = 1 → a i = c.realBit t i

def fromOther (t : T) (a b : I → Bool) (n : Nat) :=
  ∀ i, c.level i ≤ n → 1 < c.level i → a i = c.gate t b i

theorem exactPair (t : T) (a b : I → Bool) (m n : Nat)
    (mn : m ≤ n+1) (nm : n ≤ m+1)
    (ha : c.primary t a m) (hb : c.primary t b n)
    (fa : c.fromOther t a b m) (fb : c.fromOther t b a n) :
    ∀ i, (c.level i ≤ m → a i = c.realBit t i) ∧
      (c.level i ≤ n → b i = c.realBit t i) := by
  have aux (k : Nat) : ∀ i, c.level i ≤ k →
      (c.level i ≤ m → a i = c.realBit t i) ∧
      (c.level i ≤ n → b i = c.realBit t i) := by
    induction k with
    | zero =>
      intro i hi
      have := c.positive i
      omega
    | succ k ih =>
      intro i hi
      have := c.positive i
      by_cases h : c.level i = 1
      · exact ⟨fun h' => ha i h' h, fun h' => hb i h' h⟩
      have later : 1 < c.level i := by omega
      constructor
      · intro hm
        rw [fa i hm later]
        apply c.correct t b i later
        intro j hj
        exact (ih j (by omega)).2 (by omega)
      · intro hn
        rw [fb i hn later]
        apply c.correct t a i later
        intro j hj
        exact (ih j (by omega)).1 (by omega)
  exact fun i => aux (c.level i) i (by omega)

end Circuit
#print axioms guarded
#print axioms load
#print axioms anchor
#print axioms edge
#print axioms reset
#print axioms Circuit.exactPair
end CrossingSlots
