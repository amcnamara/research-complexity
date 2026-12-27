import Std

namespace LiftPrice

-- Inverse image along the suffix below one child. The target prime has
-- a private point against all strictly smaller actual columns at its gate.
variable {P Q I : Type}

theorem throughChild (fill : P → Q) (child : Q → Prop)
    (parts : I → Q → Prop) (decomp : ∀ q, child q ↔ ∃ i, parts i q)
    (p : P) (good : child (fill p))
    (privatePoint : ∀ i, parts i (fill p) →
      (∀ x, parts i (fill x) → child (fill x)) →
       ∀ x, child (fill x) → parts i (fill x)) :
    ∃ i, ∀ x, child (fill x) ↔ parts i (fill x) := by
  obtain ⟨i, hp⟩ := (decomp (fill p)).mp good
  have sub : ∀ x, parts i (fill x) → child (fill x) :=
    fun x h => (decomp _).mpr ⟨i, h⟩
  exact ⟨i, fun x => ⟨privatePoint i hp sub x, sub x⟩⟩

-- Project a successful full word to any subtree of the shared carrier.
theorem projecting (certificate : I → Q) (portion : Q → P) (works : I → Q → Prop)
    (unique : ∀ i q, works i q → q = certificate i)
    (p : P) (hit : ∃ i q, works i q ∧ portion q = p) :
    ∃ i, portion (certificate i) = p := by
  obtain ⟨i, q, ok, e⟩ := hit
  exact ⟨i, (congrArg portion (unique i q ok)).symm.trans e⟩

def fullGuard (flags base top bypass bad conflict : Bool) :=
  (flags && base) || top || (bypass && (bad || conflict))

-- P is the union of all probe bits. Validity and raw test rails can take
-- arbitrary values away from code proofs, even when several bits are set.
theorem total (p flags base top bypass bad conflict i c f : Bool)
    (disabled : p = false → top = false ∧ bypass = false)
    (active : (i && (c || !base)) = (i && f)) :
    let g := fullGuard flags base top bypass bad conflict
    ((flags && i && !g) || p || (g && flags && i && c)) =
      (p || (flags && i && f)) := by
  intro g
  cases p
  · obtain ⟨t, b⟩ := disabled rfl
    simp only [g, fullGuard, t, b, Bool.false_and, Bool.or_false,
      Bool.false_or]
    revert active
    cases flags <;> cases i <;> cases base <;> cases c <;> cases f <;> decide
  · simp

theorem bypassTest (base bad conflict : Bool) :
    (!fullGuard false base false true bad conflict) =
      (!bad && !conflict) := by
  cases bad <;> cases conflict <;> rfl

-- Numeric slack in the counting branch of (8).
theorem exponent (m b t : Nat) (hb : 1 ≤ b) (size : 1600*b ≤ m)
    (markers : t ≤ 2*b+2) :
    m / 40 + (b+1) + t ≤ m / 20 := by
  omega

#print axioms throughChild
#print axioms projecting
#print axioms total
#print axioms bypassTest
#print axioms exponent
end LiftPrice
