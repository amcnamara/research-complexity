import Std

namespace InvariantSlice

-- After a common rescaling, p is the orbit mean, u is the empirical
-- fraction, d is the tolerance, h is the local threshold.
def valid (p d h : Int) (bit : Prop) : Prop :=
  (h + d ≤ p → bit) ∧ (p ≤ h - d → ¬bit)

def assembled (k : Nat) (u d : Int) (h : Nat → Int) (localBit : Nat → Prop) :=
  ∃ w, w ≤ k ∧ h w - 2*d ≤ u ∧ localBit w

theorem guarded {k : Nat} {u d p : Int} {h : Nat → Int} {localBit : Nat → Prop}
    (near : p - d ≤ u ∧ u ≤ p + d)
    (spacing : ∀ w, w < k → h k + 4*d ≤ h w)
    (onLayer : valid p d (h k) (localBit k)) :
    assembled k u d h localBit ↔ localBit k := by
  constructor
  · rintro ⟨w, le, gate, answer⟩
    by_cases e : w = k
    · exact e ▸ answer
    · have := spacing w (by omega)
      apply onLayer.1
      omega
  · intro answer
    refine ⟨k, Nat.le_refl _, ?_, answer⟩
    have bound : ¬ p ≤ h k - d := fun x => onLayer.2 x answer
    omega

-- Two different ordinary circuits for equal means may disagree at a tie.
theorem nextAddress {d p h g : Int} {earlier later : Prop}
    (first : valid p d h earlier) (second : valid p d g later)
    (spacing : g + 2*d ≤ h) (answer : earlier) : later := by
  have : ¬ p ≤ h - d := fun x => first.2 x answer
  apply second.1
  omega

def level (n t i w d : Int) := 12*(n+t+1)*d - 4*(i+w)*d

theorem endpoints {n t i w d : Int}
    (pos : 0 < d) (weights : 0 ≤ w ∧ w ≤ n)
    (addresses : 0 ≤ i ∧ i ≤ t + 1) (slots : 1 ≤ t) :
    d ≤ level n t i w d ∧ level n t i w d + d ≤ 16*(n+t+1)*d := by
  have left := Int.mul_le_mul_of_nonneg_right (show 0 ≤ i+w by omega) (by omega : 0 ≤ d)
  have right := Int.mul_le_mul_of_nonneg_right (show i+w ≤ n+t+1 by omega) (by omega : 0 ≤ d)
  have size := Int.mul_le_mul_of_nonneg_right (show 1 ≤ n+t+1 by omega) (by omega : 0 ≤ d)
  unfold level
  simp only [Int.zero_mul, Int.one_mul, Int.mul_assoc] at *
  omega

-- Raw Boolean tests need not be nested. The shortest failing prefix
-- yields a bounded rank and its positive prefix cuts.
def prefixPass (hit : Nat → Prop) (j : Nat) := ∀ i, i ≤ j → hit i

theorem firstFailure {hit : Nat → Prop} {K f : Nat}
    (bit : f ≤ 1) (base : hit 0) (top : ¬hit (2*K))
    (paired : ∀ i, i < 2*K → i % 2 ≠ f → hit i → hit (i+1)) :
    ∃ r, r < K ∧ ∀ i, prefixPass hit i ↔ i ≤ 2*r+f := by
  have findFail : ∀ m : Nat, (∀ i, i ≤ m → hit i) ∨
      (∃ j, j ≤ m ∧ ¬hit j ∧ ∀ i, i < j → hit i) := by
    intro m
    induction m with
    | zero =>
      left
      intro i h
      rw [show i = 0 by omega]
      exact base
    | succ m ih =>
      rcases ih with ok | ⟨j, le, fail, earlier⟩
      · by_cases yes : hit (m+1)
        · left
          intro i le
          by_cases last : i = m+1
          · rw [last]
            exact yes
          · exact ok i (by omega)
        · exact Or.inr ⟨m+1, Nat.le_refl _, yes, fun i lt => ok i (by omega)⟩
      · exact Or.inr ⟨j, by omega, fail, earlier⟩
  rcases findFail (2*K) with ok | ⟨j, bound, fail, small⟩
  · exact (top (ok _ (Nat.le_refl _))).elim
  have positive : 0 < j := by
    by_cases h : j = 0
    · subst j
      exact (fail base).elim
    · omega
  have parity : (j-1) % 2 = f := by
    by_cases h : (j-1) % 2 = f
    · exact h
    · have yes := paired (j-1) (by omega) h (small (j-1) (by omega))
      rw [show j-1+1 = j by omega] at yes
      exact (fail yes).elim
  refine ⟨(j-1)/2, by omega, ?_⟩
  intro i
  constructor
  · intro h
    have : ¬ j ≤ i := fun le => fail (h j le)
    omega
  · intro le a ha
    exact small a (by omega)

#print axioms guarded
#print axioms nextAddress
#print axioms endpoints
#print axioms firstFailure
end InvariantSlice
