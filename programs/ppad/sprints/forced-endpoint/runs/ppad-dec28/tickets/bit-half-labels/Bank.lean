import Std

namespace LiteralBank

-- A word of low index bits is treated as a natural number.
-- The address table is the constant H. The only live input is slot 0.
def input (signal : Bool) (j : Nat) := if j = 0 then signal else false

def bank (H : Nat → Bool) (D : Nat) (signal : Bool) (j : Nat) :=
  H j && input signal (j ^^^ D)

theorem address (j D : Nat) : j ^^^ D = 0 ↔ j = D := by
  constructor
  · intro h
    have e := congrArg (fun z => z ^^^ D) h
    simpa [Nat.xor_assoc] using e
  · intro h
    simp [h]

theorem readback (H : Nat → Bool) (D : Nat) (s : Bool) :
    bank H D s D = (H D && s) := by
  simp [bank, input]

theorem other (H : Nat → Bool) (D j : Nat) (s : Bool) (ne : j ≠ D) :
    bank H D s j = false := by
  simp [bank, input, address, ne]

-- a and b are the latch bits on the heavy map's input and output.
-- That order reverses when the backward list is heavy.
theorem latch (a b test : Bool) :
    (b = a ∧ a = (test && !b)) ↔ (test = false ∧ a = false ∧ b = false) := by
  cases a <;> cases b <;> cases test <;> decide

-- The whole scratch bank is forced to zero on every reciprocal pair,
-- including all unused entries, and all allowed pairs extend uniquely.
theorem extension (H : Nat → Bool) (D : Nat) (s a b : Bool) (v : Nat → Bool) :
    ((∀ j, v j = bank H D s j) ∧ b = a ∧ a = (v D && !b)) ↔
    ((H D && s) = false ∧ a = false ∧ b = false ∧ ∀ j, v j = false) := by
  rw [latch]
  constructor
  · rintro ⟨hv, off, ha, hb⟩
    rw [hv, readback] at off
    refine ⟨off, ha, hb, fun j => ?_⟩
    rw [hv]
    by_cases eq : j = D
    · rw [eq, readback, off]
    · exact other H D j s eq
  · rintro ⟨off, ha, hb, hv⟩
    refine ⟨fun j => ?_, hv D, ha, hb⟩
    rw [hv]
    by_cases eq : j = D
    · rw [eq, readback, off]
    · exact (other H D j s eq).symm

#print axioms address
#print axioms extension
end LiteralBank
