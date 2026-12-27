import Std

/-!
Word separation, timer margin and numeral length for the exact-balance reduction.
The simulation cost, accepting-time description and square compiler are inputs.
-/
namespace ExactBalance

abbrev Word := List Bool

-- Process the numeral from the low end. The last remaining bit is the sentinel.
def lowFirst : Word → Nat
  | [] => 1
  | b :: xs => 2 * lowFirst xs + b.toNat

def index (w : Word) := lowFirst w.reverse

theorem band (w : Word) :
    2 ^ w.length ≤ index w ∧ index w < 2 ^ (w.length + 1) := by
  have aux (xs : Word) :
      2 ^ xs.length ≤ lowFirst xs ∧ lowFirst xs < 2 ^ (xs.length + 1) := by
    induction xs with
    | nil => decide
    | cons bit ys ih =>
      simp only [lowFirst, List.length_cons]
      rw [Nat.pow_succ 2 (ys.length + 1), Nat.pow_succ 2 ys.length]
      rw [Nat.pow_succ 2 ys.length] at ih
      cases bit <;> simp only [Bool.toNat_false, Bool.toNat_true] <;> omega
  simpa only [index, List.length_reverse] using aux w.reverse

private theorem positive (xs : Word) : 0 < lowFirst xs := by
  simpa only [index, List.reverse_reverse] using
    Nat.lt_of_lt_of_le (Nat.two_pow_pos _) (band xs.reverse).1

theorem separate {v w : Word} (h : index v = index w) : v = w := by
  have aux (xs ys : Word) (e : lowFirst xs = lowFirst ys) : xs = ys := by
    induction xs generalizing ys with
    | nil =>
      cases ys with
      | nil => rfl
      | cons b bs =>
        have := positive bs
        simp only [lowFirst] at e
        omega
    | cons a as' ih =>
      cases ys with
      | nil =>
        have := positive as'
        simp only [lowFirst] at e
        omega
      | cons b bs =>
        cases a <;> cases b <;> simp only [lowFirst, Bool.toNat_false, Bool.toNat_true] at e
        · rw [ih bs (by omega)]
        · omega
        · omega
        · rw [ih bs (by omega)]
  exact List.reverse_inj.mp (aux _ _ h)

-- The coarse choice d = p + C works even at the smallest index.
theorem margin (j p C : Nat) :
    C * (j + 2) ^ p < (j + 2) ^ (p + C) := by
  have h := Nat.lt_of_lt_of_le (Nat.lt_two_pow_self (n := C))
    (Nat.pow_le_pow_left (show 2 ≤ j + 2 by omega) C)
  rw [Nat.add_comm p C, Nat.pow_add]
  exact Nat.mul_lt_mul_of_pos_right h (Nat.pow_pos (by omega))

def ticks (d j : Nat) := 2 * j + 3 + (j + 2)^d
def square (c t : Nat) := 2 * c * (t + 1)^2
def target (c d : Nat) (w : Word) := square c (ticks d (index w))

private theorem increasing {i j c : Nat} (d : Nat) (hc : 0 < c) (h : i < j) :
    square c (ticks d i) < square c (ticks d j) := by
  have hp := Nat.pow_le_pow_left (show i + 2 ≤ j + 2 by omega) d
  have ht : ticks d i + 1 < ticks d j + 1 := by unfold ticks; omega
  exact Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left ht (by decide)) (by omega)

theorem recover {v w : Word} {c d : Nat} (hc : 0 < c)
    (h : target c d v = target c d w) : v = w := by
  rcases Nat.lt_trichotomy (index v) (index w) with lt | eq | gt
  · exact False.elim ((Nat.ne_of_lt (increasing d hc lt)) h)
  · exact separate eq
  · exact False.elim ((Nat.ne_of_lt (increasing d hc gt)) h.symm)

theorem reduction {c d : Nat} (hc : 0 < c)
    (U : Word → Prop) (A B : Nat → Prop)
    (blank : ∀ t, A t ↔ ∃ w, U w ∧ ticks d (index w) = t)
    (compiler : ∀ n, B n ↔ ∃ t, A t ∧ square c t = n)
    (y : Word) : B (target c d y) ↔ U y := by
  rw [compiler]
  constructor
  · rintro ⟨t, ht, eq⟩
    obtain ⟨w, hw, rfl⟩ := (blank t).mp ht
    exact (recover (v := w) (w := y) (d := d) hc eq) ▸ hw
  · exact fun hy => ⟨_, (blank _).mpr ⟨y, hy, rfl⟩, rfl⟩

-- A bound on the actual positive numeral, before expanding it to unary.
theorem length_bound (w : Word) {c d : Nat} (hc : 0 < c) (hd : 1 ≤ d) :
    0 < target c d w ∧
    (target c d w).log2 + 1 ≤
      (2 * c).log2 + 1 + ((w.length + 2) * d + 2) * 2 := by
  have base : index w + 2 ≤ 2 ^ (w.length + 2) := by
    have idx := (band w).2
    have two := Nat.two_pow_pos (w.length + 1)
    rw [Nat.pow_succ 2 (w.length + 1)]
    omega
  have pow_le : (index w + 2) ^ d ≤ 2 ^ ((w.length + 2) * d) := by
    rw [Nat.pow_mul]
    exact Nat.pow_le_pow_left base d
  have cell_le : index w + 2 ≤ (index w + 2) ^ d := by
    simpa using Nat.pow_le_pow_right (n := index w + 2) (by omega) hd
  have side : ticks d (index w) + 1 < 2 ^ ((w.length + 2) * d + 2) := by
    unfold ticks
    rw [Nat.pow_add _ _ 2]
    omega
  have scale : 0 < 2 * c := by omega
  have up : 2 * c < 2 ^ ((2 * c).log2 + 1) :=
    (Nat.log2_lt (Nat.ne_of_gt scale)).mp (Nat.lt_succ_self _)
  have pos : 0 < target c d w :=
    Nat.mul_pos scale (Nat.pow_pos (Nat.succ_pos _))
  refine ⟨pos, ?_⟩
  apply (Nat.log2_lt (Nat.ne_of_gt pos)).mpr
  rw [Nat.pow_add, Nat.pow_mul 2 _ 2]
  exact Nat.mul_lt_mul_of_lt_of_lt up (Nat.pow_lt_pow_left side (by decide))

def frame (w : Word) := List.replicate w.length true ++ [false] ++ w
def triple (m x : Word) (a : Nat) :=
  frame m ++ frame x ++ List.replicate a true

-- Substitute the actual padded word length. Only x varies for a fixed source.
theorem composed_length (m x : Word) (K : Nat) {c d : Nat}
    (hc : 0 < c) (hd : 1 ≤ d) :
    (target c d (triple m x (K * (x.length + 1)))).log2 + 1 ≤
      (2 * c).log2 + 1 +
        ((2 * m.length + 2 * x.length + K * (x.length + 1) + 4) * d + 2) * 2 := by
  have len : (triple m x (K * (x.length + 1))).length + 2 =
      2 * m.length + 2 * x.length + K * (x.length + 1) + 4 := by
    simp only [triple, frame, List.length_append, List.length_replicate, List.length_cons,
      List.length_nil]
    omega
  rw [← len]
  exact (length_bound _ hc hd).2

#print axioms band
#print axioms separate
#print axioms margin
#print axioms recover
#print axioms reduction
#print axioms length_bound
#print axioms composed_length

end ExactBalance
