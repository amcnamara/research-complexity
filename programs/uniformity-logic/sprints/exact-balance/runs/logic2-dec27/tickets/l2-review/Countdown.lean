import Std

/-!
Check the accepting-time arithmetic with a decreasing rank. Each digit
measures the distance to the far delimiter in its current direction.
The first head is the least significant digit. A zero consumes its next
signal by reversing in place and signalling the tail on the same tick.
-/
namespace BalanceReview

def rank (j : Nat) : List Nat → Nat
  | [] => 0
  | r :: rs => r + (j+2) * rank j rs

def tick (j : Nat) : List Nat → Option (List Nat)
  | [] => none
  | 0 :: rs => (tick j rs).map ((j+1) :: ·)
  | (r+1) :: rs => some (r :: rs)

theorem decrease (j : Nat) (ds : List Nat) :
    match tick j ds with
    | none => rank j ds = 0
    | some es => rank j ds = rank j es + 1 := by
  induction ds with
  | nil => rfl
  | cons r rs ih =>
    cases r with
    | succ r => simp only [tick, rank]; omega
    | zero =>
      cases h : tick j rs with
      | none => simp only [h] at ih; simp [tick, h, rank, ih]
      | some es =>
        simp only [h] at ih
        simp only [tick, h, Option.map, rank, ih, Nat.mul_add, Nat.mul_one]
        omega

inductive Final (j : Nat) : List Nat → Nat → Prop
  | last {ds} : tick j ds = none → Final j ds 1
  | more {ds es s} : tick j ds = some es → Final j es s → Final j ds (s+1)

theorem firstRelay (j : Nat) (ds : List Nat) (s : Nat) :
    Final j ds s ↔ s = rank j ds + 1 := by
  constructor
  · intro run
    induction run with
    | @last ds h =>
      have a := decrease j ds
      simp only [h] at a
      omega
    | @more ds es s h _ ih =>
      have a := decrease j ds
      simp only [h] at a
      omega
  · induction s generalizing ds with
    | zero => omega
    | succ s ih =>
      intro eq
      have a := decrease j ds
      cases h : tick j ds with
      | none =>
        simp only [h] at a
        have : s = 0 := by omega
        subst s
        exact .last h
      | some es =>
        simp only [h] at a
        exact .more h (ih es (by omega))

theorem full (j d : Nat) :
    rank j (List.replicate d (j+1)) + 1 = (j+2)^d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [List.replicate_succ, rank, Nat.pow_succ', ← ih, Nat.mul_add, Nat.mul_one]
    omega

def deadline (j d : Nat) := 2*j + 3 + (j+2)^d
def size (c d j : Nat) := 2*c * (deadline j d + 1)^2

-- ok j k says some test branch has stored success after k ticks.
def hit (d : Nat) (ok : Nat → Nat → Prop) (t : Nat) :=
  ∃ j s k, 0 < j ∧ Final j (List.replicate d (j+1)) s ∧
    ok j k ∧ k < s ∧ t = 2*j + 3 + s

theorem strictSize {i j c : Nat} (d : Nat) (hc : 0 < c) (hlt : i < j) :
    size c d i < size c d j := by
  have h := Nat.pow_le_pow_left (show i+2 ≤ j+2 by omega) d
  have step : deadline i d + 1 < deadline j d + 1 := by unfold deadline; omega
  exact Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left step (by decide)) (by omega)

-- Read from least to most significant bit, ending with a sentinel 1.
def readBits : List Bool → Nat
  | [] => 1
  | b :: bs => 2 * readBits bs + (if b then 1 else 0)

def tag (w : List Bool) := readBits w.reverse

theorem rangeBits (bs : List Bool) :
    2^bs.length ≤ readBits bs ∧ readBits bs < 2^(bs.length+1) := by
  induction bs with
  | nil => decide
  | cons b bs ih =>
    rw [List.length_cons, readBits, Nat.pow_succ' (n := bs.length + 1),
      Nat.pow_succ' (n := bs.length)]
    rw [Nat.pow_succ'] at ih
    split <;> omega

theorem positive (bs : List Bool) : 0 < readBits bs :=
  Nat.lt_of_lt_of_le (Nat.two_pow_pos _) (rangeBits bs).1

theorem injectBits {xs ys : List Bool} (eq : readBits xs = readBits ys) :
    xs = ys := by
  induction xs generalizing ys with
  | nil =>
    cases ys with
    | nil => rfl
    | cons b bs => have := positive bs; simp only [readBits] at eq; omega
  | cons a as ih =>
    cases ys with
    | nil => have := positive as; simp only [readBits] at eq; omega
    | cons b bs =>
      simp only [readBits] at eq
      cases a <;> cases b <;> simp at eq <;> first | omega | exact congrArg _ (ih (by omega))

theorem injectTag {x y : List Bool} (eq : tag x = tag y) : x = y :=
  List.reverse_inj.mp (injectBits eq)

-- If c fits in p bits, this exponent bounds the number of output bits.
theorem linearBits {c d p : Nat} (hc : c < 2^p) (hd : 1 ≤ d) (x : List Bool) :
    size c d (tag x) < 2^(p + 5 + (x.length+2)*d*2) := by
  have hi : tag x < 2^(x.length+1) := by
    simpa only [tag, List.length_reverse] using (rangeBits x.reverse).2
  have base : tag x + 2 ≤ 2^(x.length+2) := by
    rw [Nat.pow_succ' (n := x.length+1)]
    omega
  have scale : tag x + 2 ≤ (tag x + 2)^d := by
    simpa using Nat.pow_le_pow_right (show tag x + 2 > 0 by omega) hd
  have cap : deadline (tag x) d + 1 ≤ 3 * (2^(x.length+2))^d := by
    have := Nat.pow_le_pow_left base d
    unfold deadline
    omega
  have coeff : 2*c * 3^2 < 2^(p+5) := by
    rw [Nat.pow_add]
    omega
  calc
    _ ≤ 2*c * (3 * (2^(x.length+2))^d)^2 :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left cap 2)
    _ = 2*c * 3^2 * 2^((x.length+2)*d*2) := by
      rw [Nat.mul_pow, ← Nat.mul_assoc, Nat.pow_mul, Nat.pow_mul]
    _ < 2^(p+5) * 2^((x.length+2)*d*2) :=
      Nat.mul_lt_mul_of_pos_right coeff (Nat.two_pow_pos _)
    _ = _ := (Nat.pow_add _ _ _).symm

-- The two premises isolate the universal test and the graph compiler.
theorem pullback {c d : Nat} (hc : 0 < c) (ok : Nat → Nat → Prop)
    (U : List Bool → Prop) (B : Nat → Prop)
    (test : ∀ x, U x ↔ ∃ k, ok (tag x) k ∧ k < (tag x + 2)^d)
    (compiler : ∀ n, B n ↔ ∃ t, hit d ok t ∧ n = 2*c * (t+1)^2)
    (x : List Bool) : B (size c d (tag x)) ↔ U x := by
  rw [compiler, test]
  constructor
  · rintro ⟨t, ⟨j, s, k, _, relay, good, early, time⟩, eq⟩
    rw [firstRelay, full] at relay
    subst s t
    change size c d (tag x) = size c d j at eq
    have same : tag x = j := by
      rcases Nat.lt_trichotomy (tag x) j with lt | same | gt
      · exact False.elim ((Nat.ne_of_lt (strictSize d hc lt)) eq)
      · exact same
      · exact False.elim ((Nat.ne_of_lt (strictSize d hc gt)) eq.symm)
    rw [same]
    exact ⟨k, good, early⟩
  · rintro ⟨k, good, early⟩
    refine ⟨deadline (tag x) d, ⟨tag x, (tag x + 2)^d, k, positive x.reverse, ?_,
      good, early, rfl⟩, rfl⟩
    rw [firstRelay, full]

#print axioms firstRelay
#print axioms injectTag
#print axioms linearBits
#print axioms pullback

end BalanceReview
