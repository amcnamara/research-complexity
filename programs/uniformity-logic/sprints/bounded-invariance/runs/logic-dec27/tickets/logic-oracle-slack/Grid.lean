import Std.Tactic

/-! Exact dyadic grid inequalities and address decoding for slack windows. -/

namespace SlackGrid

/-- Integer characterization of the square root floor. -/
def Root (k a : Nat) := a*a ≤ k ∧ k < (a+1)*(a+1)

theorem unique_root {k a b : Nat} (x : Root k a) (y : Root k b) : a = b := by
  rcases Nat.lt_trichotomy a b with lt|eq|gt
  · exact False.elim (Nat.not_lt_of_ge (Nat.le_trans (Nat.mul_le_mul lt lt) y.1) x.2)
  · exact eq
  · exact False.elim (Nat.not_lt_of_ge (Nat.le_trans (Nat.mul_le_mul gt gt) x.1) y.2)

/-- Even if n+2 crosses the top of the block, the true divisor
exponent c is at most the exponent a used for the entire grid. -/
theorem exponent {n k a c : Nat} (start : 16 ≤ k) (hi : n < 2^(k+1))
    (block : Root (k+1) a) (actual : Root (n+2).log2 c) :
    c ≤ a := by
  have pow : 2 ≤ 2^(k+1) :=
    Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ k+1 by omega)
  have upper : n+2 < 2^(k+2) := by rw [Nat.pow_succ 2 (k+1)]; omega
  have log := (Nat.log2_lt (by omega : n+2 ≠ 0)).mpr upper
  have le : c*c ≤ k+1 := Nat.le_trans actual.1 (by omega)
  apply Nat.le_of_not_gt
  intro gt
  exact Nat.not_lt_of_ge (Nat.le_trans (Nat.mul_le_mul gt gt) le) block.2

theorem width {k a : Nat} (start : 16 ≤ k) (block : Root (k+1) a) :
    a ≤ k/2 := by
  by_cases few : a ≤ 2
  · omega
  have h := Nat.le_trans (Nat.mul_le_mul_right a (by omega : 3 ≤ a)) block.1
  omega

theorem mesh {n k a c s : Nat} (start : 16 ≤ k) (lo : 2^k ≤ n)
    (hi : n < 2^(k+1)) (block : Root (k+1) a) (actual : Root (n+2).log2 c)
    (ceil : n ≤ s*2^c) : 2^(k-a) ≤ s := by
  have le := exponent start hi block actual
  have small := width start block
  have less := Nat.mul_le_mul_left s (Nat.pow_le_pow_right (by decide : 0 < 2) le)
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos a)
  rw [← Nat.pow_add, Nat.sub_add_cancel (by omega : a ≤ k)]
  exact Nat.le_trans lo (Nat.le_trans ceil less)

/-- A nongrid bound strictly between two consecutive grid points.
Both finite polarities lie in the allowed slow window on fallback. -/
theorem fallback {z y t n s : Nat} (left : z < n) (right : n < y)
    (step : y ≤ z+s+1) (no : z < t) (yes : t ≤ y) :
    n ≤ t+s ∧ t ≤ n+s := by omega

theorem room (k : Nat) (start : 6 ≤ k) : k ≤ 2^(k/2) := by
  induction k using Nat.strongRecOn with
  | ind k ih =>
    by_cases small : k < 8
    · have eq : k = 6 ∨ k = 7 := by omega
      rcases eq with rfl | rfl <;> decide
    have prev := ih (k-2) (by omega) (by omega)
    rw [show k/2 = (k-2)/2+1 by omega, Nat.pow_succ]
    omega

theorem eligible {k a i : Nat} (start : 16 ≤ k) (block : Root (k+1) a)
    (elig : 2^i ≤ k) : i < 2^(k-a) := by
  have small := width start block
  have le := Nat.pow_le_pow_right (by decide : 0 < 2)
    (show k/2 ≤ k-a by omega)
  exact Nat.lt_of_lt_of_le Nat.lt_two_pow_self
    (Nat.le_trans elig (Nat.le_trans (room k (by omega)) le))

def point (k a j : Nat) := 2^k + j*2^(k-a)

theorem next_block {k a : Nat} (le : a ≤ k) :
    point k a (2^a) = 2^(k+1) := by
  unfold point
  rw [← Nat.pow_add, Nat.add_sub_of_le le, Nat.pow_succ]
  omega

theorem bracket {k a n : Nat} (le : a ≤ k) (lo : 2^k ≤ n)
    (hi : n < 2^(k+1)) :
    ∃ j, j < 2^a ∧ point k a j ≤ n ∧ n < point k a (j+1) := by
  let p := 2^(k-a)
  have hp : 0 < p := Nat.two_pow_pos _
  have full : 2^k + 2^a*p = 2^(k+1) := next_block le
  refine ⟨(n-2^k)/p, (Nat.div_lt_iff_lt_mul hp).mpr (by omega), ?_, ?_⟩
  · change 2^k + (n-2^k)/p*p ≤ n
    have := Nat.div_mul_le_self (n-2^k) p
    omega
  · change n < 2^k + ((n-2^k)/p+1)*p
    have : n-2^k < ((n-2^k)/p+1)*p :=
      (Nat.div_lt_iff_lt_mul hp).mp (Nat.lt_succ_self ((n-2^k)/p))
    omega

/-- Both formats use a high bit at h, then digits i and j of widths
h-a and a. For the second layout i is the horizon and j the source. -/
structure Slot where
  h : Nat
  a : Nat
  i : Nat
  j : Nat
  fits : a ≤ h
  high : i < 2^(h-a)
  low : j < 2^a

def Slot.q (s : Slot) := 4*(2^s.h + (s.i*2^s.a + s.j)) + 1

theorem Slot.interval (s : Slot) :
    4*2^s.h < s.q ∧ s.q < 8*2^s.h ∧ s.q % 4 = 1 := by
  have bound := Nat.mul_le_mul_right (2^s.a) (Nat.succ_le_of_lt s.high)
  rw [Nat.succ_mul, ← Nat.pow_add, Nat.sub_add_cancel s.fits] at bound
  have := s.low
  unfold q
  omega

theorem Slot.before {s t : Slot} (ordered : s.h < t.h) : s.q < t.q := by
  have le := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.succ_le_of_lt ordered)
  rw [Nat.pow_succ] at le
  have := s.interval
  have := t.interval
  omega

theorem Slot.decode {s t : Slot} (same_width : s.h = t.h → s.a = t.a)
    (same : s.q = t.q) : s.h = t.h ∧ s.i = t.i ∧ s.j = t.j := by
  have height : s.h = t.h := by
    rcases Nat.lt_trichotomy s.h t.h with lt|eq|gt
    · exact False.elim (Nat.ne_of_lt (Slot.before lt) same)
    · exact eq
    · exact False.elim (Nat.ne_of_lt (Slot.before gt) same.symm)
  have sizes := same_width height
  have sj := s.low
  have tj := t.low
  unfold q at same
  rw [height, sizes] at same
  rw [sizes] at sj
  rcases Nat.lt_trichotomy s.i t.i with lt|eq|gt
  · have next := Nat.mul_le_mul_right (2^t.a) (Nat.succ_le_of_lt lt)
    rw [Nat.succ_mul] at next
    omega
  · rw [eq] at same
    exact ⟨height,eq,by omega⟩
  · have next := Nat.mul_le_mul_right (2^t.a) (Nat.succ_le_of_lt gt)
    rw [Nat.succ_mul] at next
    omega

def linear {k a i j : Nat} (start : 16 ≤ k) (block : Root (k+1) a)
    (elig : 2^i ≤ k) (idx : j < 2^a) : Slot :=
  ⟨k,a,i,j,by have := width start block; omega,eligible start block elig,idx⟩

theorem linear_width {s t : Slot} (sa : Root (s.h+1) s.a)
    (ta : Root (t.h+1) t.a) (eq : s.h = t.h) : s.a = t.a := by
  rw [eq] at sa
  exact unique_root sa ta

theorem linear_charge {s : Slot} (n : Nat) (start : 2^s.h ≤ n) :
    point s.h s.a s.j < s.q ∧ s.q < 8*n := by
  have lt := Nat.mul_lt_mul_of_pos_right s.low (Nat.two_pow_pos (s.h-s.a))
  have := s.interval
  have edge := next_block s.fits
  unfold point at edge ⊢
  rw [Nat.pow_succ] at edge
  omega

def quadratic {b z i : Nat} (hz : z < 2^b) (hi : i < 2^b) : Slot :=
  ⟨2*b,b,z,i,by omega,by rw [show 2*b-b = b by omega]; exact hz,hi⟩

theorem quadratic_width {s t : Slot} (hs : s.h = 2*s.a)
    (ht : t.h = 2*t.a) (eq : s.h = t.h) : s.a = t.a := by omega

theorem quadratic_charge {s : Slot} (hs : s.h = 2*s.a) : 4*s.i^2 < s.q := by
  have height := s.high
  rw [show s.h-s.a = s.a by omega] at height
  have short := Nat.pow_lt_pow_left height (by decide : (2:Nat) ≠ 0)
  rw [← Nat.pow_mul, show s.a * 2 = s.h by omega] at short
  have := s.interval
  omega

end SlackGrid

#print axioms SlackGrid.mesh
#print axioms SlackGrid.fallback
#print axioms SlackGrid.bracket
#print axioms SlackGrid.eligible
#print axioms SlackGrid.Slot.decode
#print axioms SlackGrid.linear_charge
#print axioms SlackGrid.quadratic_charge
