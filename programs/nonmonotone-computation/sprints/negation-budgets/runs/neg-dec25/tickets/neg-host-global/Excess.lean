import Std

namespace HostExcess

/- In any vertex order count the members of a given component
   that have already seen at least h earlier members. -/
def late (h : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => late h n + if h ≤ n then 1 else 0

theorem contribution (h n : Nat) : late h n = n-h := by
  induction n with
  | zero => simp [late]
  | succ n ih =>
    rw [late, ih]
    split <;> omega

theorem pair (h : Nat) :
    late h h + late h h = 0 ∧ late h (2*h) = h := by
  simp only [contribution]
  omega

/- Count after skipping the two disjoint connected h-sets.
   band is the start of the actual band. -/
theorem other (band h tail : Nat) (merged : Bool)
    (lo : band ≤ tail + if merged then h else 0)
    (hi : (tail + if merged then h else 0) < band+h) :
    band ≤ tail ↔ merged = false := by
  cases merged <;> simp at * <;> omega

/- A final component has the same parity as its number of marked
   anchor components, one mark per odd component. -/
theorem markers (sizes : List Nat) :
    sizes.sum % 2 = (sizes.map (fun s => s%2)).sum % 2 := by
  induction sizes with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map, List.sum_cons]
    rw [Nat.add_mod, ih, Nat.add_mod (x%2) ((xs.map (fun s => s%2)).sum) 2, Nat.mod_mod]

/- Positive clipped output, including the boundary bands. -/
theorem clip (r j f : Nat) (b : Prop) (bit : f ≤ 1)
    (exactHere : r = j → (b ↔ f = 1)) :
    (j < r ∨ (j ≤ r ∧ b)) ↔ 2*j+1 ≤ 2*r+f := by
  by_cases h : r = j
  · rw [exactHere h]
    omega
  · omega

/- The visible data increase along the sequence. Every fall forces
   at least one unit of the same global rank. -/
theorem steps (R : Nat → Nat) (m : Nat)
    (cuts : ∀ i, i < m →
      2*R (2*i)+1 ≤ 2*R (2*i+1) ∧ 2*R (2*i+1) ≤ 2*R (2*(i+1))+1) :
    R 0 + m ≤ R (2*m) := by
  induction m with
  | zero => simp
  | succ m ih =>
    specialize ih (fun i hi => cuts i (by omega))
    obtain ⟨first, second⟩ := cuts m (by omega)
    omega

theorem recover_bit (j rest bit : Nat) (h : rest + bit = j) :
    j ≤ rest ↔ bit = 0 := by omega

theorem recover_band (j r count b : Nat) (h : r + count = j) :
    b ≤ r ∧ j ≤ b + count ↔ b = r := by omega

#print axioms recover_bit
#print axioms recover_band
#print axioms contribution
#print axioms pair
#print axioms other
#print axioms markers
#print axioms clip
#print axioms steps
end HostExcess
