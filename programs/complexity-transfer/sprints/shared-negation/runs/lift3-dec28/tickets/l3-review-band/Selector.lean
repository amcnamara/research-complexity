import Std

/-! Check the physical selector using actual right-child indicators
as the inputs to each shared NOT. -/
namespace BandCheck

/-- Intervals [lo i, mid i) and [mid i, hi i) form the two sons.
The single inverted signal is the negation of someRight. -/
def someRight {I : Type} (live cmp : I → Prop) : Prop := ∃ i, live i ∧ cmp i

theorem descend {I : Type} (lo mid hi : I → Nat) (x : Nat)
    (live : I → Prop)
    (spec : ∀ i, live i ↔ lo i ≤ x ∧ x < hi i)
    (uniq : ∀ i j, live i → live j → i = j)
    (bounds : ∀ i, lo i ≤ mid i ∧ mid i ≤ hi i) (i : I) :
    ((live i ∧ ¬ someRight live (fun j => mid j ≤ x)) ↔
        lo i ≤ x ∧ x < mid i) ∧
    ((live i ∧ mid i ≤ x) ↔ mid i ≤ x ∧ x < hi i) := by
  have h := bounds i
  constructor
  · constructor
    · rintro ⟨on, hn⟩
      exact ⟨((spec i).mp on).1, Nat.lt_of_not_ge fun le => hn ⟨i, on, le⟩⟩
    · rintro ⟨le, lt⟩
      have on := (spec i).mpr ⟨le, by omega⟩
      refine ⟨on, ?_⟩
      rintro ⟨j, oj, cut⟩
      have e := uniq i j on oj
      subst j
      omega
  · rw [spec]
    omega

/-- K-1 right ANDs, K-1 left ANDs. At a level with m
parents the shared OR uses m-1 gates, its NOT one. -/
def treeCost : Nat → Nat
  | 0 => 0
  | k+1 => treeCost k + 2*2^k + (2^k-1) + 1

theorem price (k : Nat) : treeCost k = 3*(2^k - 1) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have hp : 0 < 2^k := Nat.two_pow_pos k
    rw [treeCost, ih, Nat.pow_succ]
    omega

theorem account (p k r : Nat) (enough : r ≤ 2^k) :
    p*(p+1) + treeCost k + (r-1) + 1 ≤
      p*(p+1) + 4*(2^k-1) + k + 1 := by
  rw [price]
  omega

/-- The same permanently open positions work for every offset.
No membership information about the input word is used here. -/
theorem reserve (a baseline spare n : Nat)
    (low : baseline+n ≤ a) (high : a ≤ baseline+spare)
    (j : Nat) (hj : j ≤ n) :
    a - baseline - j ≤ spare ∧ baseline + (a - baseline - j) + j = a := by
  omega

/-- If slot t is filled up to a decreasing cutoff, a single
prefix OR of rank indicators (or a constant) supplies it. -/
theorem slot (lo w c t i j : Nat) (ht : 0 < t)
    (edge : lo + j*w + t ≤ c) (next : c < lo + (j+1)*w + t) :
    (t ≤ c - (lo+i*w) ↔ i ≤ j) := by
  constructor
  · intro h
    by_cases h' : i ≤ j
    · exact h'
    have := Nat.mul_le_mul_right w (show j+1 ≤ i by omega)
    omega
  · intro h
    have := Nat.mul_le_mul_right w h
    omega

theorem move (a baseline v w i x : Nat)
    (fits : baseline + (v+i*w) ≤ a)
    (bucket : v+i*w ≤ x ∧ x < v+(i+1)*w) :
    let y := baseline + (a - baseline - (v+i*w)) + x
    a ≤ y ∧ y < a+w := by
  rw [Nat.add_mul, Nat.one_mul] at bucket
  dsimp
  omega

/-- Interpret decisions most significant first. Both digits are
already present in the pinned selector. -/
def readBits (flip : Bool) : List Bool → Nat
  | [] => 0
  | x :: xs => (if x == flip then 0 else 2^xs.length) + readBits flip xs

theorem complement (xs : List Bool) :
    readBits false xs + readBits true xs + 1 = 2^xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.length_cons, Nat.pow_succ]
    cases x <;> simp [readBits] <;> omega

theorem digitWeight (w fixed : Nat) (xs : List Bool) :
    let j := readBits false xs
    (fixed + w*readBits true xs) + w*j = fixed + w*(2^xs.length-1) := by
  have h := complement xs
  have h' : 2^xs.length - 1 = readBits true xs + readBits false xs := by omega
  dsimp
  rw [h', Nat.mul_add, Nat.add_assoc]

#print axioms complement
#print axioms digitWeight
#print axioms descend
#print axioms price
#print axioms account
#print axioms reserve
#print axioms slot
#print axioms move
end BandCheck
