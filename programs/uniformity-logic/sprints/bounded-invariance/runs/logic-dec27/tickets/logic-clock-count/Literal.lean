import Std

namespace LiteralClock

abbrev Digits := List Bool

def val : Digits → Nat
  | [] => 0
  | b :: w => b.toNat + 2*val w

def inc : Digits → Digits
  | [] => [true]
  | false :: w => true :: w
  | true :: w => false :: inc w

/-- The first true bit in a positive canonical numeral determines the
    turn. A leading high flag on that bit eliminates the two home waits. -/
def dec : Digits → Digits
  | [] => []
  | true :: [] => []
  | true :: (a :: w) => false :: a :: w
  | false :: w => true :: dec w

def upCost : Digits → Nat
  | [] => 3
  | false :: _ => 5
  | true :: w => upCost w + 2

def downCost : Digits → Nat
  | [] => 0
  | true :: [] => 3
  | true :: (_ :: _) => 5
  | false :: w => downCost w + 2

/-- Digit part of the restore sweep. An extra two stays for every one. -/
def scan : Digits → Nat
  | [] => 0
  | false :: w => scan w + 2
  | true :: w => scan w + 4

def proper : Digits → Prop
  | [] => True
  | false :: w => w ≠ [] ∧ proper w
  | true :: w => proper w

theorem inc_nonempty (w : Digits) : inc w ≠ [] := by
  cases w with
  | nil => decide
  | cons b w => cases b <;> simp [inc]

theorem proper_inc (w : Digits) (ok : proper w) : proper (inc w) := by
  induction w with
  | nil => trivial
  | cons b w ih =>
    cases b with
    | false => exact ok.2
    | true => exact ⟨inc_nonempty _, ih ok⟩

theorem local_cost (w : Digits) (ok : proper w) :
    val (inc w) = val w + 1 ∧ dec (inc w) = w ∧
    downCost (inc w) = upCost w ∧ upCost w + scan (inc w) = 7 + scan w := by
  induction w with
  | nil => decide
  | cons b w ih =>
    cases b with
    | false =>
      cases w with
      | nil => exact False.elim (ok.1 rfl)
      | cons b w => simp [inc, val, dec, upCost, downCost, scan] <;> omega
    | true =>
      rcases ih ok with ⟨v, d, c, t⟩
      simp only [inc, val, Bool.toNat_true, Bool.toNat_false, dec, upCost,
                 downCost, scan, v, d, c]
      simp only [true_and]
      omega

def numeral : Nat → Digits
  | 0 => []
  | n+1 => inc (numeral n)

theorem canonical (n : Nat) : proper (numeral n) := by
  induction n with
  | zero => trivial
  | succ n h => exact proper_inc _ h

theorem value (n : Nat) : val (numeral n) = n := by
  induction n with
  | zero => rfl
  | succ n h => rw [numeral, (local_cost _ (canonical n)).1, h]

def build : Nat → Nat
  | 0 => 0
  | n+1 => build n + upCost (numeral n)

/-- Run the predecessor passes in reverse order. Parameter n is an
    observer bound. The machine exits when the high mark disappears. -/
def drain : Nat → Digits → Nat
  | 0, _ => 0
  | n+1, w => downCost w + drain n (dec w)

theorem reversible_time (n : Nat) : drain n (numeral n) = build n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have h := local_cost (numeral n) (canonical n)
    rw [drain, numeral, h.2.1, h.2.2.1, ih, build, Nat.add_comm]

theorem pay (n : Nat) : build n + scan (numeral n) = 7*n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have := (local_cost (numeral n) (canonical n)).2.2.2
    rw [build, numeral, Nat.mul_succ]
    omega

def setup (n : Nat) := 1 + build n + (scan (numeral n) + 3)
def cycle (n : Nat) := drain n (numeral n) + (scan (numeral n) + 3)

theorem cancellation (n : Nat) : setup n = 7*n+4 ∧ cycle n = 7*n+3 := by
  have := pay n
  unfold setup cycle
  rw [reversible_time]
  omega

def nested (n : Nat) : Nat → Nat
  | 0 => 0
  | r+1 => cycle n + n * nested n r

def poly (n : Nat) : Nat → Nat
  | 0 => 0
  | r+1 => 7*n+3 + n * poly n r

def T (r m : Nat) := setup (m+2) + nested (m+2) r

theorem equation (r m : Nat) : T r m = 7*(m+2)+4 + poly (m+2) r := by
  have e (n : Nat) : nested n r = poly n r := by
    induction r with
    | zero => rfl
    | succ i h => rw [nested, (cancellation _).2, h, poly]
  rw [T, (cancellation _).1, e]

theorem strict (r : Nat) {m k : Nat} (hm : m < k) : T r m < T r k := by
  have h : poly (m+2) r ≤ poly (k+2) r := by
    induction r with
    | zero => simp [poly]
    | succ i ih =>
      rw [poly, poly]
      exact Nat.add_le_add (by omega) (Nat.mul_le_mul (by omega) ih)
  rw [equation, equation]
  omega

theorem reserve {n r : Nat} (hr : 0 < r) : n^r ≤ nested n r := by
  cases r with
  | zero => omega
  | succ r =>
    induction r with
    | zero => rw [nested, (cancellation n).2, Nat.pow_one]; omega
    | succ r ih =>
      rw [nested, Nat.pow_succ']
      exact Nat.le_trans (Nat.mul_le_mul_left _ (ih (by omega))) (Nat.le_add_left _ _)

def L (m : Nat) := (m+1).log2 + 1

theorem cells {K e : Nat} (he : 0 < e) (hk : K ≤ e^2) (m : Nat) :
    K * (L m)^2 ≤ (L (T (2*e) m))^2 := by
  have u : 2^L m ≤ (m+2)^2 := by
    rw [L, Nat.pow_succ', Nat.pow_two]
    exact Nat.mul_le_mul (by omega) (Nat.le_trans (Nat.log2_self_le (by omega)) (by omega))
  have s : 2^(e*L m) ≤ T (2*e) m + 1 := by
    rw [Nat.mul_comm e, Nat.pow_mul]
    apply Nat.le_trans (Nat.pow_le_pow_left u e)
    rw [← Nat.pow_mul]
    have := reserve (n := m+2) (r := 2*e) (by omega)
    unfold T
    omega
  have := (Nat.le_log2 (by omega : T (2*e) m + 1 ≠ 0)).mpr s
  apply Nat.le_trans (Nat.mul_le_mul_right _ hk)
  rw [← Nat.mul_pow]
  exact Nat.pow_le_pow_left (Nat.le.step this) _

#print axioms local_cost
#print axioms cancellation
#print axioms equation
#print axioms strict
#print axioms reserve
#print axioms cells
end LiteralClock
