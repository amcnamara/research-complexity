import Std

/- Relevant fields are decoded by local functions. A field supported in
   one part needs no saved inputs. For the others record the joint values
   of the union of the selected inputs. -/
namespace TrustedFace

variable {Y B J : Type}
abbrev Word (Y : Type) := Y → Bool

def inside (block : Y → B) (used : J → Y → Prop) (j : J) :=
  ∃ b, ∀ i, used j i → block i = b

def save (block : Y → B) (used : J → Y → Prop) (i : Y) :=
  ∃ j, ¬ inside block used j ∧ used j i

def mix (block : Y → B) (row : B → Word Y) : Word Y :=
  fun i => row (block i) i

theorem restore [Nonempty B]
    (block : Y → B) (used : J → Y → Prop)
    (decode : Word Y → J → Bool)
    (reads : ∀ x y j, (∀ i, used j i → x i = y i) → decode x j = decode y j)
    (val : J → Bool) (row : B → Word Y)
    (ok : ∀ b j, decode (row b) j = val j)
    (eq : ∀ b c i, save block used i → row b i = row c i)
    (j : J) : decode (mix block row) j = val j := by
  by_cases single : inside block used j
  · obtain ⟨b, h⟩ := single
    refine (reads _ (row b) j ?_).trans (ok b j)
    intro i hi
    simp only [mix, h i hi]
  · obtain ⟨b⟩ := ‹Nonempty B›
    refine (reads _ (row b) j ?_).trans (ok b j)
    intro i hi
    exact eq (block i) b i ⟨j, single, hi⟩

/-- Only a counterexample to the batch condition must yield a
    truthful no instance. No promise closure of products is assumed. -/
theorem force [Nonempty B]
    (block : Y → B) (used : J → Y → Prop)
    (decode : Word Y → J → Bool)
    (reads : ∀ x y j, (∀ i, used j i → x i = y i) → decode x j = decode y j)
    (val : J → Bool) (row : B → Word Y)
    (ok : ∀ b j, decode (row b) j = val j)
    (eq : ∀ b c i, save block used i → row b i = row c i)
    (legal yes Q accept : Word Y → Prop)
    (empty : ∀ x, (∀ j, decode x j = val j) → ¬ Q x → legal x ∧ ¬ yes x)
    (sound : ∀ x, legal x → accept x → yes x)
    (replay : accept (mix block row)) : Q (mix block row) := by
  apply Classical.byContradiction
  intro bad
  obtain ⟨h, hn⟩ := empty _ (restore block used decode reads val row ok eq) bad
  exact hn (sound _ h replay)

/-- A fixed offset in a periodic array cannot be within the same
    short window of a different copy, either horizontally or vertically. -/
theorem aligned (p i j r : Nat) (gap : 33 + r < p)
    (a : p*i ≤ p*j + 33 + r) (b : p*j ≤ p*i + 33 + r) : i = j := by
  by_cases h : i < j
  · have m := Nat.mul_le_mul_left p (show i+1 ≤ j from h)
    rw [Nat.mul_succ] at m
    omega
  by_cases g : j < i
  · have m := Nat.mul_le_mul_left p (show j+1 ≤ i from g)
    rw [Nat.mul_succ] at m
    omega
  omega

#print axioms restore
#print axioms force
#print axioms aligned
end TrustedFace
