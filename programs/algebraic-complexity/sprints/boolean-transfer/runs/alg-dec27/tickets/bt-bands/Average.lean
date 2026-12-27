import Std

/-!
Mixed differences over the simplex in (11) of allpaths.md.
The zero boundary and stabilization identities apply at a fixed input,
including when caps at the other positions are below their weights.
-/

namespace BandAverage

def stable : List Nat → (List Nat → Bool) → Prop
  | [], _ => True
  | w :: ws, f =>
    (∀ xs, f (0 :: xs) = false) ∧
    (∀ i, w ≤ i → ∀ xs, f ((i+1) :: xs) = f (i :: xs)) ∧
    (∀ i, stable ws (fun xs => f (i :: xs)))

theorem combine (ws : List Nat) (f g : List Nat → Bool)
    (hf : stable ws f) (hg : stable ws g) :
    stable ws (fun xs => f xs ^^ g xs) := by
  induction ws generalizing f g with
  | nil => trivial
  | cons w ws ih =>
    rw [stable] at hf hg ⊢
    refine ⟨?_, ?_, ?_⟩
    · intro xs
      rw [hf.1, hg.1]
      rfl
    · intro i h xs
      rw [hf.2.1 i h, hg.2.1 i h]
    · exact fun i => ih _ _ (hf.2.2 i) (hg.2.2 i)

def addFirst (f : Nat → Bool) : Nat → Bool
  | 0 => false
  | n+1 => addFirst f n ^^ f n

theorem congrFirst (b : Nat) (f g : Nat → Bool)
    (e : ∀ i, i < b → f i = g i) : addFirst f b = addFirst g b := by
  induction b with
  | zero => rfl
  | succ b ih =>
    rw [addFirst, addFirst, ih (fun i hi => e i (by omega)), e b (by omega)]

theorem telescope (f : Nat → Bool) (b : Nat) :
    addFirst (fun i => f (i+1) ^^ f i) b = (f b ^^ f 0) := by
  induction b with
  | zero => simp [addFirst]
  | succ b ih =>
    rw [addFirst, ih]
    cases f 0 <;> cases f b <;> cases f (b+1) <;> rfl

/-- Select the first positive cap i+1 and charge it before recursing. -/
def simplex : Nat → Nat → (List Nat → Bool) → Bool
  | 0, _, f => f []
  | n+1, b, f => addFirst (fun i =>
      simplex n (b-(i+1)) (fun xs => f ((i+1) :: xs) ^^ f (i :: xs))) b

theorem simplexZero (n b : Nat) :
    simplex n b (fun _ => false) = false := by
  induction n generalizing b with
  | zero => rfl
  | succ n ih =>
    rw [simplex]
    simp only [Bool.false_xor, ih]
    induction b with
    | zero => rfl
    | succ b hb => simpa [addFirst] using hb

theorem capValue (w b : Nat) (f : Nat → Bool) (bound : w ≤ b)
    (st : ∀ i, w ≤ i → f (i+1) = f i) : f b = f w := by
  induction b with
  | zero =>
    have e : w = 0 := by omega
    rw [e]
  | succ b ih =>
    by_cases h : w ≤ b
    · rw [st b h, ih h]
    · have e : w = b+1 := by omega
      rw [e]

/-- Evaluation on the degree-budget simplex recovers the stabilized value. -/
theorem recover (ws : List Nat) (b : Nat) (f : List Nat → Bool)
    (st : stable ws f) (budget : ws.sum ≤ b) :
    simplex ws.length b f = f ws := by
  induction ws generalizing f b with
  | nil => rfl
  | cons w ws ih =>
    rw [stable] at st
    rw [List.sum_cons] at budget
    rw [List.length_cons, simplex]
    let values := fun i => f (i :: ws)
    calc
      _ = addFirst (fun i => values (i+1) ^^ values i) b := by
        apply congrFirst
        intro i hi
        by_cases h : w ≤ i
        · have zero : (fun xs => f ((i+1) :: xs) ^^ f (i :: xs)) =
              (fun _ => false) := by
            funext xs
            simp [st.2.1 i h xs]
          rw [zero, simplexZero]
          simp [values, st.2.1 i h ws]
        · exact ih (b-(i+1)) _ (combine ws _ _ (st.2.2 (i+1)) (st.2.2 i)) (by omega)
      _ = _ := by
        rw [telescope, capValue w b values (by omega) (fun i h => st.2.1 i h ws)]
        simp [values, st.1 ws]

#print axioms BandAverage.recover
end BandAverage
