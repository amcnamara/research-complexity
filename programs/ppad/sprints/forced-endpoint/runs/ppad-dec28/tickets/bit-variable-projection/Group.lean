import Std

namespace VariableProjection.Group

-- A pattern occurs on count[i] rows. Each independent query group
-- needs q rows, and fragments of different patterns may not be mixed.
def total : List Nat → Nat
  | [] => 0
  | a :: xs => a + total xs

theorem groups (count : List Nat) (q : Nat) (pos : 0 < q) :
    total count ≤ total (count.map (· / q)) * q + count.length * (q-1) := by
  induction count with
  | nil => simp [total]
  | cons a xs ih =>
    rw [List.map_cons, List.length_cons, total, total, Nat.add_mul, Nat.succ_mul]
    have prod := Nat.mod_add_div a q
    rw [Nat.mul_comm q] at prod
    have rem := Nat.mod_lt a pos
    omega

def prefixes (b : Nat) (j : Nat) : Nat := (j + b - 1) / b

theorem roundUp (b j : Nat) (pos : 0 < b) :
    j ≤ prefixes b j * b ∧ prefixes b j * b ≤ j + b - 1 := by
  unfold prefixes
  have prod := Nat.mod_add_div (j+b-1) b
  rw [Nat.mul_comm b] at prod
  have rem := Nat.mod_lt (j+b-1) pos
  omega

theorem overall (chosen : List Nat) (b : Nat) (pos : 0 < b) :
    total (chosen.map (prefixes b)) * b ≤ total chosen + chosen.length * b := by
  induction chosen with
  | nil => simp [total]
  | cons j xs ih =>
    rw [List.map_cons, List.length_cons, total, total, Nat.add_mul, Nat.succ_mul]
    have := roundUp b j pos
    omega

-- g=pools*b, one extra prefix per pattern suffices.
theorem fits (chosen : List Nat) (b pools : Nat) (pos : 0 < b)
    (want : total chosen = pools * b) (small : chosen.length ≤ pools) :
    total (chosen.map (prefixes b)) ≤ 2 * pools := by
  have h := overall chosen b pos
  have t := Nat.mul_le_mul_right b small
  have bound : total (chosen.map (prefixes b)) * b ≤ (2*pools) * b := by
    rw [Nat.mul_assoc]
    omega
  exact Nat.le_of_mul_le_mul_right bound pos

-- Distinct address values occupy distinct physical array locations
-- even though repeated requests may eventually read one location.
structure Selection (g q N : Nat) where
  loc : Fin g → Fin q → Fin N
  separate : ∀ i j u v, loc i u = loc j v → i = j ∧ u = v

variable {g q N : Nat}

def packed (s : Selection g q N) (data : Fin g → Fin q → Bool)
    (j : Fin N) : Prop :=
  ∃ i a, s.loc i a = j ∧ data i a = true

theorem extract (s : Selection g q N) (data : Fin g → Fin q → Bool)
    (i : Fin g) (a : Fin q) : packed s data (s.loc i a) ↔ data i a = true := by
  constructor
  · rintro ⟨j,b,eq,t⟩
    obtain ⟨rfl,rfl⟩ := s.separate j i b a eq
    exact t
  · intro h
    exact ⟨i,a,rfl,h⟩

#print axioms groups
#print axioms roundUp
#print axioms fits
#print axioms extract
end VariableProjection.Group
