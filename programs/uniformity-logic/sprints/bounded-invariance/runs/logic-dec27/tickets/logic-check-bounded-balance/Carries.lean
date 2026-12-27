import Std

namespace OpenRows

-- Rational slopes in [1,6]. The rational itself is only used to
-- construct witnesses. The finite fields never store its denominator.
structure Slope where
  a : Nat
  b : Nat
  pos : 0 < b
  lo : b ≤ a
  hi : a ≤ 6*b

def next (s : Slope) : Slope :=
  if h : s.a ≤ 3*s.b then
    ⟨2*s.a, s.b, s.pos, by have := s.lo; omega, by omega⟩
  else
    ⟨s.a, s.b*3, by have := s.pos; omega, by omega, by have := s.hi; omega⟩

def row : Nat → Slope
  | 0 => ⟨1, 1, by decide, by decide, by decide⟩
  | t+1 => next (row t)

def floorAt (s : Slope) (i : Nat) : Int := (↑(i*s.a/s.b : Nat) : Int)
def digit (s : Slope) (i : Nat) := floorAt s (i+1) - floorAt s i
def carry (s : Slope) (i : Nat) :=
  if s.a ≤ 3*s.b then 2*floorAt s i - floorAt (next s) i
  else floorAt s i - 3*floorAt (next s) i

theorem floorBounds (x b : Nat) (pos : 0 < b) :
    x / b * b ≤ x ∧ x < x / b * b + b := by
  refine ⟨Nat.div_mul_le_self _ _, ?_⟩
  have h := (Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_self (x/b))
  rwa [Nat.succ_mul] at h

theorem digits (s : Slope) (i : Nat) : 1 ≤ digit s i ∧ digit s i ≤ 6 := by
  obtain ⟨u, v⟩ := floorBounds (i*s.a) s.b s.pos
  have lo : i*s.a/s.b + 1 ≤ (i+1)*s.a/s.b := by
    rw [Nat.le_div_iff_mul_le s.pos, Nat.succ_mul, Nat.succ_mul]
    have := s.lo
    omega
  have hi : (i+1)*s.a/s.b < i*s.a/s.b + 7 := by
    rw [Nat.div_lt_iff_lt_mul s.pos, Nat.succ_mul, Nat.add_mul]
    have := s.hi
    omega
  unfold digit floorAt
  omega

theorem doubled (x b : Nat) (pos : 0 < b) :
    2*(x/b) ≤ (2*x)/b ∧ (2*x)/b < 2*(x/b)+2 := by
  obtain ⟨u, v⟩ := floorBounds x b pos
  rw [Nat.le_div_iff_mul_le pos, Nat.div_lt_iff_lt_mul pos,
      Nat.add_mul, Nat.mul_assoc]
  omega

theorem carries (s : Slope) (i : Nat) : -1 ≤ carry s i ∧ carry s i ≤ 2 := by
  unfold carry floorAt next
  by_cases h : s.a ≤ 3*s.b
  · simp only [h, if_true, dif_pos, Nat.mul_left_comm i 2 s.a]
    have := doubled (i*s.a) s.b s.pos
    omega
  · simp only [if_neg h, dif_neg h, ← Nat.div_div_eq_div_mul]
    omega

/-- For any finite rectangle use A = carry s i and B = carry s (i+1).
    The successor row is needed only away from the last-row cut. -/
theorem fields (t i : Nat) :
    let s := row t
    1 ≤ digit s i ∧ digit s i ≤ 6 ∧
    -1 ≤ carry s i ∧ carry s i ≤ 2 ∧
    -1 ≤ carry s (i+1) ∧ carry s (i+1) ≤ 2 ∧
    (if s.a ≤ 3*s.b then 2*digit s i - digit (row (t+1)) i
     else digit s i - 3*digit (row (t+1)) i) = carry s (i+1) - carry s i := by
  refine ⟨(digits _ _).1, (digits _ _).2, (carries _ _).1, (carries _ _).2,
    (carries _ _).1, (carries _ _).2, ?_⟩
  simp only [row, carry, digit]
  split <;> omega

#print axioms digits
#print axioms carries
#print axioms fields
end OpenRows
