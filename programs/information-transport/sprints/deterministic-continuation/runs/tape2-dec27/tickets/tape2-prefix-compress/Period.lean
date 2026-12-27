import Std

/- The scanning code stores a segment of whole pieces, then possibly a literal
overflow. A piece can be represented by any type W, e.g. Fin s → Bool.
Only the used codes need to decode injectively. -/
namespace PrefixCompress

theorem periodicTest {Code W : Type} (count d : Nat) (hd : 0 < d)
    (code : Nat → Code) (word : Code → W) (target : Nat → W)
    (canonical : ∀ i j, i < count → j < count →
      word (code i) = word (code j) → code i = code j)
    (repeatTarget : ∀ i, target (i + d) = target i) :
    (∀ i, i < count → word (code i) = target i) ↔
    (∀ i, i < count → i < d → word (code i) = target i) ∧
    (∀ i, i + d < count → code (i + d) = code i) := by
  constructor
  · intro allMatch
    constructor
    · exact fun i hi _ => allMatch i hi
    · intro i hi
      have hi' : i < count := by omega
      apply canonical (i + d) i hi hi'
      rw [allMatch _ hi, allMatch _ hi', repeatTarget]
  · rintro ⟨first, same⟩ i
    induction i using Nat.strongRecOn with
    | ind i ih =>
      intro hi
      by_cases h : i < d
      · exact first i hi h
      · have hsum : i - d + d = i := by omega
        have earlier := ih (i - d) (by omega) (by omega)
        have eq := same (i - d) (by omega)
        have per := repeatTarget (i - d)
        rw [hsum] at eq per
        rw [eq, earlier, per]

/-- A frame at the final dimension uses at most two halves and zero.
This rules out exactly the event that would require a size change. -/
theorem noOverflow {W : Type} (zero a b u v r : W)
    (shape : ∀ w, w = u ∨ w = v ∨ w = r → w = zero ∨ w = a ∨ w = b)
    (hu : u ≠ zero) (hv : v ≠ zero) (hr : r ≠ zero)
    (huv : u ≠ v) (hru : r ≠ u) (hrv : r ≠ v) : False := by
  have U := (shape u (Or.inl rfl)).resolve_left hu
  have V := (shape v (Or.inr (Or.inl rfl))).resolve_left hv
  have R := (shape r (Or.inr (Or.inr rfl))).resolve_left hr
  rcases U with rfl | rfl <;> rcases V with eq | eq <;>
    rcases R with eq' | eq' <;> subst_vars <;> contradiction

/-- The total width allocated through the current full or partial strip
uses at most twice its width, including the first failed guesses. -/
theorem stripSum (s : Nat) (f : Nat → Nat)
    (first : f 0 = s) (step : ∀ i, f (i + 1) = f i + s * 2 ^ (i + 1))
    (i : Nat) : f i + s = 2 * (s * 2 ^ i) := by
  induction i with
  | zero => simp [first, Nat.two_mul]
  | succ i ih =>
    rw [step i, Nat.pow_succ, ← Nat.mul_assoc]
    omega

#print axioms periodicTest
#print axioms noOverflow
#print axioms stripSum

end PrefixCompress
