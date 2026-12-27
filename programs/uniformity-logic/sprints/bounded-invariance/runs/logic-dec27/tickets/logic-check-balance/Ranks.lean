import Std

namespace BalanceCheck

/- Zero-based ranks in the two subsequences of the auxiliary order. -/
def stage (u v : Nat) : Nat → Nat → Nat → Prop
  | 0, _, _ => False
  | k+1, x, y =>
    x < u ∧ y < v ∧ ((x = 0 ∧ y = 0) ∨
      ∃ i j, stage u v k i j ∧ x = i+1 ∧ y = j+1)

theorem atStage (u v k x y : Nat) :
    stage u v k x y ↔ x < u ∧ y < v ∧ x = y ∧ x < k := by
  induction k generalizing x y with
  | zero => simp [stage]
  | succ k ih =>
    rw [stage]
    constructor
    · rintro ⟨hx, hy, h | ⟨i, j, h, _, _⟩⟩
      · omega
      · rw [ih] at h
        omega
    · rintro ⟨hx, hy, eq, endBound⟩
      refine ⟨hx, hy, ?_⟩
      by_cases h : x = 0
      · left
        omega
      · right
        refine ⟨x-1, y-1, (ih _ _).mpr ?_, ?_, ?_⟩ <;> omega

theorem lastPair (u v : Nat) :
    (∃ k x y, stage u v k x y ∧ x+1 = u ∧ y+1 = v) ↔
    u = v ∧ 0 < u := by
  constructor
  · rintro ⟨k, x, y, h, _, _⟩
    rw [atStage] at h
    omega
  · rintro ⟨eq, pos⟩
    refine ⟨u, u-1, v-1, (atStage ..).mpr ?_, ?_, ?_⟩ <;> omega

def ticks (d j : Nat) := 2*j+3+(j+2)^d
def size (s d j : Nat) := s + 12*(ticks d j + 1)*(2*ticks d j + 1)
def bound (s d n : Nat) := if n = 0 then 0 else size s d n

theorem sizeStrict (s d i j : Nat) (h : i < j) : size s d i < size s d j := by
  have step : ticks d i < ticks d j := by
    have := Nat.pow_le_pow_left (n := i+2) (m := j+2) (by omega) d
    unfold ticks
    omega
  unfold size
  apply Nat.add_lt_add_left
  apply Nat.mul_lt_mul_of_lt_of_le <;> omega

theorem inclusive (s d j n : Nat) (pos : 0 < j) :
    size s d j ≤ bound s d n ↔ j ≤ n := by
  unfold bound
  split
  · have := sizeStrict s d 0 j pos
    omega
  · rcases Nat.lt_trichotomy j n with lt | eq | gt
    · have := sizeStrict s d j n lt
      omega
    · simp [eq]
    · have := sizeStrict s d n j gt
      omega

#print axioms atStage
#print axioms lastPair
#print axioms sizeStrict
#print axioms inclusive
end BalanceCheck
