import Std

namespace GirthCutoff

-- B q = sum of 3^i over i from 0 through q+1.
def B : Nat → Nat
  | 0 => 4
  | q+1 => 3*B q+1

def N (q : Nat) := 2^(2*q+4)

theorem reserve (q : Nat) : B q + 5 ≤ N q := by
  induction q with
  | zero => decide
  | succ q ih =>
    have step : N (q+1) = N q * 4 := by
      unfold N
      rw [show 2*(q+1)+4 = (2*q+4)+2 by omega, Nat.pow_add]
    rw [B, step]
    omega

-- A permitted girth lower bound d ensures n < 2^d. Minimality is unnecessary.
theorem large {q n d : Nat} (many : N q ≤ n) (guard : n < 2^d) :
    B q + 5 ≤ n ∧ 2*(q+1)+1 < d := by
  refine ⟨Nat.le_trans (reserve q) many, ?_⟩
  apply Nat.lt_of_not_ge
  intro small
  have le : d ≤ 2*q+4 := by omega
  have bound : 2^d ≤ N q := Nat.pow_le_pow_right (by decide) le
  omega

-- W n z records the existence of a graph in the class with z true starts.
-- The comparison theorem supplies the second hypothesis for each witness.
theorem finiteSearch (W : Nat → Nat → Prop) (q H : Nat)
    (uniform : ∀ n z, W n z → ∃ d : Nat, n < 2^d ∧
      (B q + 5 ≤ n → 2*(q+1)+1 < d → z = 0 ∨ z = n)) :
    (∃ n z, 0 < n ∧ n ≤ H ∧ W n z ∧ 2*z = n) ↔
    (∃ n z, 0 < n ∧ n < N q ∧ W n z ∧ 2*z = n ∧ n ≤ H) := by
  constructor
  · rintro ⟨n, z, pos, le, w, eq⟩
    refine ⟨n, z, pos, ?_, w, eq, le⟩
    obtain ⟨d, guard, same⟩ := uniform n z w
    apply Nat.lt_of_not_ge
    intro many
    obtain ⟨room, tree⟩ := large many guard
    rcases same room tree with h | h <;> omega
  · rintro ⟨n, z, pos, _, w, eq, le⟩
    exact ⟨n, z, pos, le, w, eq⟩

#print axioms reserve
#print axioms large
#print axioms finiteSearch
end GirthCutoff
