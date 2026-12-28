import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Order.Monotone.Basic

/-!
Values below are the actual inputs to NOT gates. The guesses fed into
the old circuit use the complemented bits. Lex order reads the head first.
-/
namespace ShallowReview

def joinBit (guess test tail : Bool) : Bool :=
  if guess then (test && tail) else (test || tail)

def guard : List Bool → List Bool → Bool → Bool
  | g :: gs, t :: ts, z => joinBit g t (guard gs ts z)
  | _, _, z => z

def expected : List Bool → List Bool → Bool → Bool
  | g :: gs, t :: ts, z => if g == t then expected gs ts z else t
  | _, _, z => z

-- Readings agree until and including the first discrepancy. The suffix
-- after a discrepancy need not be correct. On a tie we need the true answer.
inductive Consistent : List Bool → List Bool → List Bool → Bool → Bool → Prop
  | empty (z : Bool) : Consistent [] [] [] z z
  | matchBit {g a t : List Bool} {z out b : Bool} :
      Consistent g a t z out → Consistent (b :: g) (b :: a) (b :: t) z out
  | differ {g a t : List Bool} {z out b c : Bool} :
      b ≠ c → Consistent (b :: g) (c :: a) (c :: t) z out

theorem guarded {g a t : List Bool} {z out : Bool} (h : Consistent g a t z out) :
    guard g t z = expected g a out := by
  induction h with
  | empty => rfl
  | @matchBit g a t z out b _ ih =>
    cases b <;> simp [guard, expected, joinBit, ih]
  | @differ g a t z out b c ne =>
    cases b <;> cases c <;> simp_all [guard, expected, joinBit]

-- Interleaving uses only a bound on the positive transcripts.
theorem capacity {m j k : ℕ} (le : j ≤ k) (a b : Fin m → ℕ)
    (cross : ∀ i, a i < b i)
    (prior : ∀ i l, i < l → b l ≤ a i)
    (prefixes : Finset ℕ)
    (covered : ∀ i, a i / 2 ^ (k-j) ∈ prefixes) :
    m * 2 ^ j ≤ prefixes.card * 2 ^ k := by
  let w := 2 ^ (k-j)
  have hw : 0 < w := Nat.two_pow_pos _
  have ha : StrictAnti a := fun i l h => lt_of_lt_of_le (cross l) (prior i l h)
  let encode : Fin m → ↥prefixes × Fin w := fun i =>
    (⟨a i / w, covered i⟩, ⟨a i % w, Nat.mod_lt _ hw⟩)
  have hi : Function.Injective encode := by
    intro i l h
    apply ha.injective
    have e : a i / w = a l / w := congrArg (fun z => z.1.val) h
    have f : a i % w = a l % w := congrArg (fun z => z.2.val) h
    calc
      a i = a i % w + w * (a i / w) := (Nat.mod_add_div _ _).symm
      _ = a l % w + w * (a l / w) := by rw [e, f]
      _ = a l := Nat.mod_add_div _ _
  have h := Fintype.card_le_of_injective encode hi
  have count : m ≤ prefixes.card * w := by simpa using h
  have mul := Nat.mul_le_mul_right (2^j) count
  simpa only [w, Nat.mul_assoc, ← pow_add, Nat.sub_add_cancel le] using mul

#print axioms guarded
#print axioms capacity

end ShallowReview
