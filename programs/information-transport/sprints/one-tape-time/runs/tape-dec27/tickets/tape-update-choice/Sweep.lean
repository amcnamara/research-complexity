import Std

/- Integer counts for one sweep, using a common denominator D for each
   independent divider test. A test with numerator w succeeds on w of the D
   outcomes. Outcomes after the first success can be filled in freely. -/
namespace Sweep

def weights : Nat → List Nat
  | 0 => []
  | h+1 => weights h ++ (64^h :: weights h)

theorem sumAppend (l r : List Nat) : (l ++ r).sum = l.sum + r.sum := by
  induction l with
  | nil => simp
  | cons x l ih => simp [ih, Nat.add_assoc]

theorem weightIdentity (h : Nat) :
    62 * (weights h).sum + 2^h = 64^h := by
  induction h with
  | zero => simp [weights]
  | succ h ih =>
    rw [weights, sumAppend, List.sum_cons, Nat.pow_succ, Nat.pow_succ]
    omega

def quiet (D : Nat) : List Nat → Nat
  | [] => 1
  | x::xs => (D-x) * quiet D xs

theorem quietLe (D : Nat) (xs : List Nat) :
    quiet D xs ≤ D^xs.length := by
  induction xs with
  | nil => simp [quiet]
  | cons x xs ih =>
    rw [quiet, List.length_cons, Nat.pow_succ, Nat.mul_comm _ D]
    exact Nat.mul_le_mul (Nat.sub_le D x) ih

def hits (D : Nat) (xs : List Nat) := D^xs.length - quiet D xs

theorem parts (D : Nat) (xs : List Nat) :
    hits D xs + quiet D xs = D^xs.length :=
  Nat.sub_add_cancel (quietLe D xs)

/-- Union bound over a list of independent tests. This also works when
    a numerator exceeds D, using truncated natural subtraction. -/
theorem unionBound (D : Nat) (xs : List Nat) :
    D * hits D xs ≤ xs.sum * D^xs.length := by
  induction xs with
  | nil => simp [hits, quiet]
  | cons x xs ih =>
    have H : hits D (x::xs) ≤ D * hits D xs + x * quiet D xs := by
      apply Nat.le_of_add_le_add_right (b := quiet D (x::xs))
      rw [parts, quiet, Nat.add_assoc, ← Nat.add_mul, List.length_cons, Nat.pow_succ,
          Nat.mul_comm _ D]
      conv => lhs; rhs; rw [← parts D xs]
      rw [Nat.mul_add]
      exact Nat.add_le_add_left (Nat.mul_le_mul_right _ (by omega)) _
    calc
      _ ≤ D * (D * hits D xs + x * quiet D xs) := Nat.mul_le_mul_left D H
      _ ≤ D * (xs.sum * D^xs.length + x * D^xs.length) :=
        Nat.mul_le_mul_left D (Nat.add_le_add ih (Nat.mul_le_mul_left _ (quietLe D xs)))
      _ = _ := by
        rw [← Nat.add_mul, List.sum_cons, List.length_cons, Nat.pow_succ,
            Nat.add_comm xs.sum, Nat.mul_comm D, Nat.mul_assoc]

/- A genuine subtree consists of two copies of the same lower subtree
   flanking the middle. X counts all outcomes in one half and Y the quiet
   outcomes. D is the denominator, w the numerator for the middle. -/
def miss (D w X Y : Nat) := (X-Y)*D*X + Y*(D-w)*(X-Y)
def mid (w X Y : Nat) := Y*w*X

theorem partition (h : Y ≤ X) (hw : w ≤ D) :
    miss D w X Y + mid w X Y + Y*(D-w)*Y = X*D*X := by
  unfold miss mid
  have e := Nat.sub_add_cancel h
  have v := Nat.sub_add_cancel hw
  calc
    _ = (X-Y)*D*X + Y*(D-w)*(X-Y) + Y*(D-w)*Y + Y*w*X := by omega
    _ = _ := by
      rw [Nat.add_assoc ((X-Y)*D*X), ← Nat.mul_add, e, Nat.add_assoc,
          ← Nat.add_mul (Y*(D-w)), ← Nat.mul_add, v, ← Nat.add_mul, ← Nat.add_mul, e]

theorem decisive (h : Y ≤ X) (hw : w ≤ D) (small : D*(X-Y) ≤ W*X)
    (gap : 62*W ≤ w) :
    31 * miss D w X Y ≤ miss D w X Y + mid w X Y := by
  have left : (X-Y)*D*X ≤ W*X*X := by
    rw [Nat.mul_comm (X-Y)]
    exact Nat.mul_le_mul_right _ small
  have right : Y*(D-w)*(X-Y) ≤ W*X*X := by
    calc
      _ ≤ X*D*(X-Y) := Nat.mul_le_mul_right _ (Nat.mul_le_mul h (Nat.sub_le _ _))
      _ = (X-Y)*D*X := by ac_rfl
      _ ≤ _ := left
  have bound : 31 * miss D w X Y ≤ X*w*X := by
    calc
      _ ≤ 31 * (W*X*X + W*X*X) := Nat.mul_le_mul_left _ (Nat.add_le_add left right)
      _ = 62 * W*X*X := by
        rw [← Nat.two_mul, ← Nat.mul_assoc]
        rw [← Nat.mul_assoc (31*2), ← Nat.mul_assoc (31*2)]
      _ ≤ w*X*X := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ gap)
      _ = _ := by ac_rfl
  have cover := partition h hw
  have quietPart : Y*(D-w)*Y ≤ X*(D-w)*X :=
    Nat.mul_le_mul (Nat.mul_le_mul_right _ h) h
  have middlePart : X*(D-w)*X + X*w*X = X*D*X := by
    rw [← Nat.add_mul, ← Nat.mul_add, Nat.sub_add_cancel hw]
  omega

theorem sweep (h a : Nat) (enough : h+1 ≤ a) :
    let D := 64^a
    let w := 64^h
    let X := D^(weights h).length
    let Y := quiet D (weights h)
    31 * miss D w X Y ≤ miss D w X Y + mid w X Y := by
  dsimp
  apply decisive (W := (weights h).sum) (quietLe _ _)
  · exact Nat.pow_le_pow_right (by decide) (by omega)
  · exact unionBound _ _
  · rw [← weightIdentity h]
    exact Nat.le_add_right _ _

#print axioms weightIdentity
#print axioms unionBound
#print axioms partition
#print axioms decisive
#print axioms sweep

end Sweep

/- A weighted binary tree records good and bad outcomes in successive
   trials. Different histories can have different conditional laws. -/
namespace Votes

inductive Trials
  | done (mass : Nat)
  | node (good bad : Trials)

open Trials

def mass : Trials → Nat
  | done z => z
  | node g b => mass g + mass b

inductive Valid : Nat → Trials → Prop
  | halt (n z : Nat) : Valid n (done z)
  | advance {g b n} (l : Valid n g) (r : Valid n b)
      (p : 16 * mass b ≤ mass g + mass b) : Valid (n+1) (node g b)

def tail : Nat → Trials → Nat
  | 0, x => mass x
  | _+1, done _ => 0
  | k+1, node g b => tail (k+1) g + tail k b

theorem bound {t n} (valid : Valid n t) (k : Nat) :
    16^k * tail k t ≤ 2^n * mass t := by
  induction valid generalizing k with
  | halt n z =>
    cases k with
    | zero =>
      rw [tail, Nat.pow_zero, Nat.one_mul]
      exact Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide))
    | succ k => simp [tail]
  | @advance g b n _ _ p good bad =>
    cases k with
    | zero =>
      rw [tail, Nat.pow_zero, Nat.one_mul]
      exact Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide))
    | succ k =>
      have one := good (k+1)
      have two : 16^(k+1) * tail k b ≤ 2^n * (mass g + mass b) := by
        calc
          _ = 16 * (16^k * tail k b) := by rw [Nat.pow_succ]; ac_rfl
          _ ≤ 16 * (2^n * mass b) := Nat.mul_le_mul_left _ (bad k)
          _ = 2^n * (16 * mass b) := by ac_rfl
          _ ≤ _ := Nat.mul_le_mul_left _ p
      have first := Nat.le_trans one (Nat.mul_le_mul_left (2^n) (Nat.le_add_right _ (mass b)))
      rw [tail, Nat.mul_add, mass, Nat.pow_succ 2 n, Nat.mul_comm _ 2,
          Nat.mul_assoc, Nat.two_mul]
      exact Nat.add_le_add first two

theorem majority {t s} (h : Valid (2*s) t) :
    4^s * tail s t ≤ mass t := by
  have hb := bound h s
  rw [show 16 = 4*4 by decide, Nat.mul_pow, Nat.mul_assoc,
      Nat.pow_mul, show 2^2 = 4 by decide] at hb
  exact Nat.le_of_mul_le_mul_left hb (Nat.pow_pos (by decide))

#print axioms bound
#print axioms majority

end Votes
