import Std.Tactic

namespace BandCount

/-- At one length, m cells of width 2^s, every fifth cell available. -/
structure Row where
  m : Nat
  s : Nat

def selected (r : Row) := (r.m + 4) / 5
def cost (r : Row) := r.m * (r.s+1)
def choices (r : Row) := (2^r.s+1) ^ selected r

/-- The extra option is absence. It is essential at width one. -/
theorem options (s : Nat) : 2^(s+1) ≤ (2^s+1)^2 := by
  rw [Nat.pow_succ 2 s]
  have pos := Nat.two_pow_pos s
  have large : 2 ≤ 2^s+1 := Nat.succ_le_succ pos
  rw [Nat.pow_two]
  exact Nat.mul_le_mul (Nat.le_succ _) large

theorem one (r : Row) : 2^cost r ≤ choices r ^ 10 := by
  have split : r.m ≤ 5 * selected r := by unfold selected; omega
  have a := Nat.mul_le_mul_right (r.s+1) split
  have b := Nat.pow_le_pow_right (n := 2) (by decide) a
  rw [Nat.pow_mul' 2 (5 * selected r)] at b
  have d := Nat.pow_le_pow_left (options r.s) (5*selected r)
  apply Nat.le_trans b
  unfold choices
  rw [← Nat.pow_mul (2^r.s+1)] at d
  rw [← Nat.pow_mul (2^r.s+1)]
  have same : 2 * (5 * selected r) = selected r * 10 := by omega
  rw [same] at d
  exact d

def weight : List Row → Nat
  | [] => 0
  | r :: rs => cost r + weight rs

def patterns : List Row → Nat
  | [] => 1
  | r :: rs => choices r * patterns rs

theorem allRows (rows : List Row) : 2 ^ weight rows ≤ patterns rows ^ 10 := by
  induction rows with
  | nil => simp [weight, patterns]
  | cons r rs ih =>
    rw [weight, patterns, Nat.pow_add, Nat.mul_pow]
    exact Nat.mul_le_mul (one r) ih

theorem morePatterns (rows : List Row) (F R : Nat) (pos : 0 < F)
    (retained : F ≤ 4 * weight rows) (budget : 64 * (R*R) ≤ F) :
    2 ^ (R*R) < patterns rows := by
  apply Nat.lt_of_not_le
  intro small
  have count := Nat.le_trans (allRows rows) (Nat.pow_le_pow_left small 10)
  rw [← Nat.pow_mul] at count
  have lt : R*R * 10 < weight rows := by omega
  exact Nat.not_le_of_gt (Nat.pow_lt_pow_of_lt (by decide) lt) count

theorem freshBudget (F H R : Nat) (fit : R*R+H+R < 2*F) :
    2 ^ (R*R) * 2^H * 2^R < 2 ^ (2*F) := by
  rw [← Nat.pow_add, ← Nat.pow_add]
  exact Nat.pow_lt_pow_of_lt (by decide) fit

#print axioms options
#print axioms morePatterns
#print axioms freshBudget

end BandCount
