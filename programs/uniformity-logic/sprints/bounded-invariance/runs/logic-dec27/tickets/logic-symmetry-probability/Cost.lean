import Std

namespace QuarterCost

def letters : Nat → Nat × Nat
  | 0 => (1, 0)
  | h+1 =>
    let (a, b) := letters h
    (3*a+4*b, 2*a+3*b)

def row (h : Nat) : Nat := 116*(letters h).1 + 164*(letters h).2

def base : Nat → Nat
  | 0 => row 0
  | h+1 => base h + 2^(h+1)*row (h+1)

def size (k h t : Nat) : Nat := k*(base h + (t+1)*row h)

def height (t : Nat) : Nat := if t = 0 then 0 else t.log2+1

theorem capacity (t h : Nat) : height t ≤ h ↔ t < 2^h := by
  unfold height
  split
  · subst t
    simp [Nat.pow_pos]
  · exact Nat.log2_lt (by assumption)

theorem fits (t : Nat) : t < 2^height t :=
  (capacity t _).mp (Nat.le_refl _)

theorem short (t : Nat) : 2^height t ≤ 2*(t+1) := by
  unfold height
  split
  · simp; omega
  · rw [Nat.pow_succ]
    have := Nat.log2_self_le (n := t) (by assumption)
    omega

theorem rowpos (h : Nat) : 0 < row h := by
  induction h with
  | zero => decide
  | succ h ih =>
    simp only [row, letters] at *
    omega

theorem monotone {i j : Nat} (le : i ≤ j) : row i ≤ row j ∧ base i ≤ base j := by
  induction le with
  | refl => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | step ij ih =>
    rename_i j
    constructor
    · apply Nat.le_trans ih.1
      simp only [row, letters]
      omega
    · exact Nat.le_trans ih.2 (Nat.le_add_right _ _)

theorem minimum (k t h : Nat) (ok : t < 2^h) :
    size k (height t) t ≤ size k h t := by
  obtain ⟨a, b⟩ := monotone ((capacity t h).mpr ok)
  exact Nat.mul_le_mul_left _ (Nat.add_le_add b (Nat.mul_le_mul_left _ a))

theorem strict {k t u : Nat} (hk : 0 < k) (lt : t < u) :
    size k (height t) t < size k (height u) u := by
  have le := (capacity t _).mpr (Nat.lt_trans lt (fits u))
  obtain ⟨a, b⟩ := monotone le
  apply Nat.mul_lt_mul_of_pos_left _ hk
  exact Nat.add_lt_add_of_le_of_lt b
    (Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right (Nat.succ_lt_succ lt)
      (rowpos (height t))) (Nat.mul_le_mul_left _ a))

theorem cells (h : Nat) : (letters h).1 + (letters h).2 ≤ 7^h := by
  induction h with
  | zero => decide
  | succ h ih =>
    rw [Nat.pow_succ]
    simp only [letters]
    omega

theorem level (h : Nat) : 2^h*row h ≤ 164*14^h := by
  have r : row h ≤ 164*7^h := by
    unfold row
    have := cells h
    omega
  apply Nat.le_trans (Nat.mul_le_mul_left _ r)
  rw [Nat.mul_left_comm, ← Nat.mul_pow]
  exact Nat.le_refl _

theorem summed (h : Nat) : base h ≤ 328*14^h := by
  induction h with
  | zero => decide
  | succ h ih =>
    have l := level (h+1)
    rw [Nat.pow_succ] at l
    rw [base, Nat.pow_succ]
    omega

theorem polynomial (k t : Nat) : size k (height t) t ≤ k*(492*(2*(t+1))^4) := by
  have bound : 14^height t ≤ (2*(t+1))^4 := by
    apply Nat.le_trans (Nat.pow_le_pow_left (show 14 ≤ 2^4 by decide) _)
    rw [← Nat.pow_mul, Nat.mul_comm, Nat.pow_mul]
    exact Nat.pow_le_pow_left (short t) _
  have b := summed (height t)
  have r := Nat.le_trans (Nat.mul_le_mul_right (row (height t))
    (show t+1 ≤ 2^height t from fits t)) (level _)
  apply Nat.mul_le_mul_left
  omega

-- The accepting time is a strictly increasing function of input length.
def time (d j : Nat) := 2*j + 3 + (j+2)^d
def cost (k d j : Nat) := size k (height (time d j)) (time d j)
def bound (k d j : Nat) := if j = 0 then 0 else cost k d j

theorem transfer {k j : Nat} (hk : 0 < k) (d n : Nat) (hj : 0 < j) :
    cost k d j ≤ bound k d n ↔ j ≤ n := by
  have pos : 0 < cost k d j := by
    apply Nat.mul_pos hk
    exact Nat.lt_of_lt_of_le (Nat.mul_pos (Nat.succ_pos _) (rowpos _))
      (Nat.le_add_left _ _)
  have inc : ∀ i l, i < l → cost k d i < cost k d l := by
    intro i l lt
    apply strict hk
    have := Nat.pow_le_pow_left (n := i+2) (m := l+2) (by omega) d
    unfold time
    omega
  unfold bound
  split
  · omega
  · rcases Nat.lt_trichotomy j n with lt | eq | gt
    · have := inc _ _ lt
      omega
    · simp [eq]
    · have := inc _ _ gt
      omega

-- A passing size contains a real history. A history can be realized
-- at minimum height. We impose no restriction on additional sizes.
theorem inclusive {k : Nat} (hk : 0 < k) (d n : Nat) (W pass : Nat → Prop)
    (extract : ∀ m, pass m → ∃ j h, 0 < j ∧ W j ∧ time d j < 2^h ∧
      size k h (time d j) ≤ m)
    (build : ∀ j, 0 < j → W j → pass (cost k d j)) :
    (∃ m, 0 < m ∧ m ≤ bound k d n ∧ pass m) ↔
    ∃ j, 0 < j ∧ j ≤ n ∧ W j := by
  constructor
  · rintro ⟨m, _, le, hit⟩
    obtain ⟨j, h, hj, w, ok, low⟩ := extract m hit
    exact ⟨j, hj, (transfer hk d n hj).mp
      (Nat.le_trans (minimum k _ h ok) (Nat.le_trans low le)), w⟩
  · rintro ⟨j, hj, le, w⟩
    refine ⟨cost k d j, ?_, (transfer hk d n hj).mpr le, build j hj w⟩
    have := (transfer hk d 0 hj)
    simp [bound, Nat.not_le_of_lt hj] at this
    omega

#print axioms capacity
#print axioms minimum
#print axioms strict
#print axioms polynomial
#print axioms transfer
#print axioms inclusive
end QuarterCost
