import Std

namespace PrescribedInput

/-- On a row of length s, the low digit alone ranges over [0,m).
    Expand by the forward image on the nonwrapping successor relation. -/
def covered (m s : Nat) : Nat → Nat → Prop
  | 0, x => x < s ∧ x < m
  | j+1, x => covered m s j x ∨
    ∃ y, covered m s j y ∧ y+1 = x ∧ x < s

theorem exactRange (m s j x : Nat) (pos : 0 < m) :
    covered m s j x ↔ x < s ∧ x < m+j := by
  induction j generalizing x with
  | zero => simp [covered]
  | succ j ih =>
    rw [covered, ih]
    constructor
    · rintro (a|⟨y,h,eq,lt⟩)
      · omega
      rw [ih] at h
      omega
    · intro h
      by_cases a : x < m+j
      · exact Or.inl ⟨h.1,a⟩
      exact Or.inr ⟨x-1,(ih _).mpr (by omega),by omega,h.1⟩

theorem inputSize (m s : Nat) (pos : 0 < m) :
    (∃ x, x < s ∧ ¬ covered m s 3 x) ↔ m+3 < s := by
  constructor
  · rintro ⟨x,lt,h⟩
    rw [exactRange m s 3 x pos] at h
    omega
  · intro lt
    exact ⟨m+3,lt,fun h => (Nat.lt_irrefl _)
      (((exactRange m s 3 _ pos).mp h).2)⟩

/-- Transfer at the lower endpoint requires the actual row answer at
    that length. No monotonicity in the machine input is assumed. -/
theorem exactAt {M graph : Nat → Prop} (k start : Nat) (large : start ≤ k)
    (read : ∀ j, start ≤ j → ∀ n, 2^j ≤ n → n < 2^(j+1) →
       (graph n ↔ M (j+1))) :
    graph (2^k) ↔ M (k+1) :=
  read k large _ (Nat.le_refl _) (by
    rw [Nat.pow_succ]
    have h : 0 < 2^k := Nat.pow_pos (by decide)
    omega)

#print axioms exactRange
#print axioms inputSize
#print axioms exactAt
end PrescribedInput
