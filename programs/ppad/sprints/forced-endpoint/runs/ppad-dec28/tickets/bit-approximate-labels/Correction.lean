import Std

namespace ApproximateLabels

-- want is the external requested bit, have is the endpoint reading,
-- truth is H(u) for the same record. No independence is assumed.
structure Test where
  want : Bool
  haveBit : Bool
  truth : Bool

def eqBit (x y : Bool) : Int := if x = y then 1 else 0
def keep (a : Test) := eqBit a.want a.haveBit
def actual (a : Test) := eqBit a.want a.truth
def cost (a : Test) := if a.haveBit = a.truth then 0 else 1
def sign (a : Test) : Int := if a.want = a.haveBit then -1 else 1
def child (a : Test) := eqBit (!a.haveBit) a.truth

theorem split_bit (a : Test) :
    keep a + sign a * child a = actual a := by
  obtain ⟨w,h,b⟩ := a
  cases w <;> cases h <;> cases b <;> decide

def errors : List Test → Nat
  | [] => 0
  | a :: xs => cost a + errors xs

def target : List Test → Int
  | [] => 1
  | a :: xs => actual a * target xs

-- Branch on each selector bit, omitting the second term when
-- the allowance is exhausted. The child factors form a product.
def truncated : List Test → Nat → Int
  | [], _ => 1
  | a :: xs, 0 => keep a * truncated xs 0
  | a :: xs, k+1 =>
    keep a * truncated xs (k+1) + sign a * child a * truncated xs k

theorem sparse_exact (xs : List Test) (k : Nat) (small : errors xs ≤ k) :
    truncated xs k = target xs := by
  induction xs generalizing k with
  | nil => simp [truncated, target]
  | cons a xs ih =>
    rw [errors] at small
    by_cases h : a.haveBit = a.truth
    · have good : keep a = actual a := by simp [keep, actual, h]
      have van : child a = 0 := by
        simp [child, eqBit, h]
      have tail := ih k (by omega)
      cases k <;> simp [truncated, target, good, van, tail]
    · have one : cost a = 1 := by simp [cost, h]
      cases k with
      | zero => omega
      | succ k =>
        rw [truncated, ih (k+1) (by omega), ih k (by omega),
            ← Int.add_mul, split_bit, target]

-- The lifts can have different errors, signs, and multiplicities.
structure Lift where
  weight : Int
  records : List Test

def mass : List Lift → Int
  | [] => 0
  | a :: xs => a.weight + mass xs

def signed (k : Nat) : List Lift → Int
  | [] => 0
  | a :: xs => a.weight * truncated a.records k + signed k xs

theorem combine (k : Nat) (xs : List Lift) (answer : Int)
    (ok : ∀ a ∈ xs, errors a.records ≤ k ∧ target a.records = answer) :
    signed k xs = mass xs * answer := by
  induction xs with
  | nil => simp [signed, mass]
  | cons a xs ih =>
    have hd := ok a (by simp)
    have tl := ih (by intro b hb; exact ok b (by simp [hb]))
    rw [signed, sparse_exact _ _ hd.1, hd.2, tl, mass, Int.add_mul]

theorem corrected (k : Nat) (xs : List Lift) (answer : Int)
    (balance : mass xs = 1)
    (ok : ∀ a ∈ xs, errors a.records ≤ k ∧ target a.records = answer) :
    signed k xs = answer := by
  rw [combine _ _ answer ok, balance, Int.one_mul]

-- Each use replaces t current records by exactly b fixed slots,
-- including the harmless padding. Counts need not be powers of two.
inductive Steps (t b : Nat) : Nat → Nat → Nat → Prop
  | stop (n : Nat) (done : n < t) : Steps t b n 0 n
  | call (n j r : Nat) (rest : Steps t b (n+b) j r) : Steps t b (n+t) (j+1) r

theorem telescope {t b n j r : Nat} (s : Steps t b n j r) (h : b < t) :
    n = j*(t-b) + r ∧ r < t := by
  induction s with
  | stop n done => simp [done]
  | call n j r _ ih => rw [Nat.succ_mul]; omega

theorem charge {t b n j r : Nat} (s : Steps t b n j r)
    (h : b < t) (ratio : 8*b = 7*t) : j*t ≤ 8*n := by
  have := telescope s h
  calc
    j*t = j*(8*(t-b)) := by rw [show 8*(t-b) = t by omega]
    _ = 8*(j*(t-b)) := Nat.mul_left_comm _ _ _
    _ ≤ 8*n := by omega

#print axioms split_bit
#print axioms sparse_exact
#print axioms corrected
#print axioms telescope
#print axioms charge
end ApproximateLabels
