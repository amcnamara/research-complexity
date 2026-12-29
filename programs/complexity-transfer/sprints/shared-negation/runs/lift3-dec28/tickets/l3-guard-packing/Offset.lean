import Std

namespace NonuniformCells

-- B is the maximum cell length in a given range, e its last word,
-- a the left end of the first flagged cell. t is the supplied word.
def offset (t a B : Nat) := min (B - 1) (t - a)
def target (a v e last : Nat) := min last (min (e+1) (a+v))

theorem monotone {x y a b B : Nat}
    (words : x ≤ y) (first : b ≤ a) : offset x a B ≤ offset y b B := by
  unfold offset
  omega

-- A positive in the tested range starts at or after its first flag.
-- An exterior positive needs no such assumption.
theorem accepts {t a B e v last : Nat}
    (ge : e < t ∨ (a ≤ t ∧ v ≤ offset t a B)) :
    target a v e last ≤ t := by
  unfold target
  unfold offset at ge
  omega

-- A negative in the tested range is at or before the last word
-- of its first flagged cell. The strict bound t < a+B is essential.
theorem rejects {t a B e v last : Nat} (word : t ≤ last)
    (le : (t < a ∧ a ≤ e) ∨ (t ≤ e ∧ t < a+B ∧ offset t a B ≤ v)) :
    t ≤ target a v e last := by
  unfold target
  unfold offset at le
  omega

-- For two internal saves below the clipped ceiling, a nondecreasing
-- cell start can only increase the observed drop.
theorem drop {x y a b B : Nat} (pos : a ≤ x) (next : x ≤ y)
    (flag : b ≤ a) (reg : offset y b B < B-1) :
    y-x ≤ offset y b B - offset x a B := by
  unfold offset at *
  omega

-- The grid supplies monotone V in place of the actual (tag, answer).
-- Stretch the two endpoints of V into the final two padded positions.
def stretch (V D Q : Nat) :=
  if V < 2*(D-1) then V else 2*(Q-1) + (if 2*(D-1) < V then 1 else 0)

theorem padded {D Q : Nat} (room : D ≤ Q) (z w : Nat)
    (h : z ≤ w) : stretch z D Q ≤ stretch w D Q := by
  unfold stretch
  repeat' split
  all_goals omega

-- The number of all lower/higher tests along a chain of partitions
-- telescopes even before reusing any test gates.
theorem bill (q : Nat) (len size count : Nat → Nat)
    (shrink : ∀ a < q, len (a+1) ≤ len a)
    (price : ∀ a < q, 2*count a ≤ len 0*(len a - len (a+1)))
    (zero : size 0 = 0)
    (add : ∀ a < q, size (a+1) = size a + count a) :
    2*size q ≤ len 0*(len 0-len q) := by
  have prefixBound (i : Nat) (hi : i ≤ q) :
      len i ≤ len 0 ∧ 2*size i ≤ len 0*(len 0-len i) := by
    induction i with
    | zero => simp [zero]
    | succ i ih =>
      obtain ⟨h, s⟩ := ih (by omega)
      have l := shrink i hi
      have c := price i hi
      have a := add i hi
      have diff : len 0-len (i+1) = (len 0-len i) + (len i-len (i+1)) := by omega
      rw [diff, Nat.mul_add]
      constructor <;> omega
  exact (prefixBound q (Nat.le_refl q)).2

#print axioms bill
#print axioms monotone
#print axioms accepts
#print axioms rejects
#print axioms drop
#print axioms padded
end NonuniformCells
