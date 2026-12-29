import Std

/- Signed list coefficients and integer finite differences.
   No division of a gap or enumeration of exponentially many witnesses
   is part of the reduction. Lists here give the finite identities. -/
namespace SignedCheck

abbrev Seq := Nat → Int

def seed : Seq := fun k => if k = 0 then 1 else 0

-- A positive tag may occur zero times or once.
def addOne (c : Seq) : Seq
  | 0 => c 0
  | k+1 => c (k+1) + c k

-- For a negative tag the nonempty choices remove one copy of
-- it and flip the sign. It remains available for further copies.
def subOne (c : Seq) : Seq
  | 0 => c 0
  | k+1 => c (k+1) - subOne c k

theorem cancelAdd (c : Seq) : subOne (addOne c) = c := by
  funext k
  induction k with
  | zero => rfl
  | succ k ih => rw [subOne, addOne, ih]; omega

theorem cancelSub (c : Seq) : addOne (subOne c) = c := by
  funext k
  cases k with
  | zero => rfl
  | succ k => rw [addOne, subOne]; omega

-- Order all nonzero tags. True means positive, false negative.
def coeff : List Bool → Seq
  | [] => seed
  | true :: xs => addOne (coeff xs)
  | false :: xs => subOne (coeff xs)

def total : List Bool → Int
  | [] => 0
  | true :: xs => total xs + 1
  | false :: xs => total xs - 1

def shift : Nat → Seq → Seq
  | 0, c => c
  | n+1, c => shift n (addOne c)

def pascal (n : Nat) := shift n seed

theorem commute (n : Nat) (c : Seq) : shift n (addOne c) = addOne (shift n c) := by
  induction n generalizing c with
  | zero => rfl
  | succ n ih => exact ih (addOne c)

theorem nextRow (n : Nat) : pascal (n+1) = addOne (pascal n) := commute n seed

-- The shifted count is nonnegative. Intermediate suffixes may be
-- arbitrarily negative. No matching of opposite tags is required.
theorem normalize (xs : List Bool) (n m : Nat) (h : total xs + n = (m : Int)) :
    shift n (coeff xs) = pascal m := by
  induction xs generalizing n m with
  | nil =>
    rw [total] at h
    have e : n = m := by omega
    subst m
    rfl
  | cons a xs ih =>
    cases a with
    | true =>
      rw [total] at h
      exact ih (n+1) m (by omega)
    | false =>
      rw [total] at h
      cases n with
      | succ n => rw [coeff, shift, cancelSub]; exact ih n m (by omega)
      | zero =>
        have e := ih 0 (m+1) (by omega)
        rw [shift, nextRow] at e
        rw [shift, coeff, e, cancelAdd]

theorem twoValues (xs : List Bool) (h : total xs = -1 ∨ total xs = 2) :
    shift 1 (coeff xs) 3 = if 0 < total xs then 1 else 0 := by
  rcases h with e | e
  · rw [normalize xs 1 0 (by omega), e]
    rfl
  · rw [normalize xs 1 3 (by omega), e]
    rfl

theorem high (n j : Nat) (h : n < j) : pascal n j = 0 := by
  induction n generalizing j with
  | zero =>
    change (if j = 0 then (1 : Int) else 0) = 0
    rw [if_neg (by omega)]
  | succ n ih =>
    obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : j ≠ 0)
    rw [nextRow, addOne, ih (j+1) (by omega), ih j (by omega), Int.add_zero]


def dot (a b : Seq) : Nat → Int
  | 0 => a 0 * b 0
  | j+1 => dot a b j + a (j+1) * b (j+1)

theorem dotAdd (a b : Seq) (n : Nat) :
    dot (addOne a) b (n+1) = dot a (fun j => b j + b (j+1)) n + a (n+1) * b (n+1) := by
  induction n with
  | zero =>
    simp only [dot, addOne, Int.add_mul, Int.mul_add]
    omega
  | succ n ih =>
    rw [dot, ih, addOne, Int.add_mul, dot, Int.mul_add]
    omega

def diffs (f : Seq) : Nat → Seq
  | 0 => f
  | n+1 => fun i => diffs f n (i+1) - diffs f n i

theorem newton (f : Seq) (m i : Nat) :
    dot (pascal m) (fun j => diffs f j i) m = f (i + m) := by
  induction m generalizing i with
  | zero => simp [dot, pascal, shift, seed, diffs]
  | succ m ih =>
    have e : (fun j => diffs f j i + diffs f (j+1) i) = (fun j => diffs f j (i+1)) := by
      funext j
      simp only [diffs]
      omega
    rw [nextRow, dotAdd, high m _ (by omega), Int.zero_mul, Int.add_zero]
    rw [e, ih, show i+1+m = i+(m+1) by omega]

theorem pad (b : Seq) (m n : Nat) (h : m ≤ n) :
    dot (pascal m) b n = dot (pascal m) b m := by
  induction n with
  | zero =>
    have hm : m = 0 := by omega
    subst m
    rfl
  | succ n ih =>
    by_cases eq : m = n+1
    · rw [eq]
    rw [dot, high m _ (by omega), Int.zero_mul, Int.add_zero, ih (by omega)]

def threshold (B : Nat) : Seq := fun i => if B < i then 1 else 0

theorem bounded (xs : List Bool) (B : Nat)
    (lo : -(B : Int) ≤ total xs) (hi : total xs ≤ (B : Int)) :
    dot (shift B (coeff xs)) (fun j => diffs (threshold B) j 0) (2*B)
      = if 0 < total xs then 1 else 0 := by
  let m := (total xs + B).toNat
  have eq : total xs + B = (m : Int) := by unfold m; omega
  rw [normalize xs B m eq, pad _ m _ (by omega), newton, Nat.zero_add, threshold]
  split <;> split <;> omega

-- Every input to the difference table is a bit. The integer
-- coefficients at order j therefore use at most j+1 magnitude bits.
theorem coefficientBound (B j i : Nat) :
    (diffs (threshold B) j i).natAbs ≤ 2^j := by
  induction j generalizing i with
  | zero =>
    simp only [diffs, threshold, Nat.pow_zero]
    split <;> decide
  | succ j ih =>
    simp only [diffs, Nat.pow_succ]
    exact Nat.le_trans (Int.natAbs_sub_le _ _) (by
      have a := ih i
      have b := ih (i+1)
      omega)

#print axioms coefficientBound

#print axioms cancelAdd
#print axioms cancelSub
#print axioms normalize
#print axioms twoValues
#print axioms newton
#print axioms bounded

end SignedCheck
