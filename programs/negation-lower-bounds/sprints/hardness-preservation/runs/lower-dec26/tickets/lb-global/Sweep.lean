import Std

/- Fix the raw input. Each fork stores the bit entering a NOT
   given the earlier guessed NOT inputs, before that NOT is applied.
   The tree denotes evaluations, not copies of circuit gates. -/
namespace Address

inductive Trace : Nat → Type where
  | out (b : Bool) : Trace 0
  | fork {d : Nat} (b : Bool) (next : Bool → Trace d) : Trace (d+1)

def value : {d : Nat} → Trace d → Nat
  | 0, .out b => b.toNat
  | d+1, .fork b next => (if b then 2^(d+1) else 0) + value (next b)

theorem bound {d} (t : Trace d) : value t < 2^(d+1) := by
  induction t with
  | out b => cases b <;> decide
  | @fork d b next ih =>
    have := ih b
    simp only [value, Nat.pow_succ 2 (d+1)]
    split <;> omega

def maj (x y z : Bool) := (x && y) || ((x || y) && z)

-- Here a names the proposed rank (the actual input wires carry its complement).
def sweep : {d : Nat} → Trace d → Nat → Bool → Bool
  | 0, .out b, _, even => b || even
  | d+1, .fork b next, a, even =>
    let bit := decide (2^d ≤ a)
    maj b (!bit) (sweep (next bit) (a % 2^d) even)

theorem compare {d} (t : Trace d) (a : Nat) (even : Bool) (ha : a < 2^d) :
    sweep t a even = true ↔ 2*a + (!even).toNat ≤ value t := by
  induction t generalizing a with
  | out b =>
    have : a = 0 := by simp at ha; omega
    subst a
    cases b <;> cases even <;> decide
  | @fork d b next ih =>
    have pos := Nat.two_pow_pos d
    rw [Nat.pow_succ] at ha
    have hb := bound (next b)
    rw [Nat.pow_succ] at hb
    have smaller := Nat.mod_lt a pos
    have small : (!even).toNat ≤ 1 := by cases even <;> decide
    by_cases hi : 2^d ≤ a
    · have rem : a % 2^d = a - 2^d := by
        rw [Nat.mod_eq_sub_mod hi, Nat.mod_eq_of_lt (by omega)]
      cases b <;> simp only [sweep, hi, decide_true, maj, Bool.not_true,
        value, Nat.pow_succ, Bool.false_and, Bool.true_and, Bool.false_or,
        Bool.true_or, Bool.false_eq_true, Bool.and_false, ↓reduceIte, Nat.zero_add, ih _ _ smaller] <;>
        constructor <;> intro <;> first | trivial | omega
    · have rem : a % 2^d = a := Nat.mod_eq_of_lt (by omega)
      cases b <;> simp only [sweep, hi, decide_false, maj, Bool.not_false,
        value, Nat.pow_succ, Bool.false_and, Bool.true_and, Bool.false_or,
        Bool.true_or, Bool.true_eq, Bool.false_eq_true, ↓reduceIte, Nat.zero_add, ih _ _ smaller] <;>
        constructor <;> intro <;> first | trivial | omega

-- Signed bisection: the next score threshold is twice the middle rank.
def recover (ask : Nat → Bool) : Nat → Nat → Nat
  | 0, lo => 2*lo + (ask (2*lo+1)).toNat
  | d+1, lo =>
    let mid := lo + 2^d
    recover ask d (if ask (2*mid) then mid else lo)

theorem recover_exact (ask : Nat → Bool) (s : Nat)
    (cuts : ∀ j, ask j = true ↔ j ≤ s)
    (d lo : Nat) (lv : 2*lo ≤ s) (hv : s < 2*(lo + 2^d)) :
    recover ask d lo = s := by
  induction d generalizing lo with
  | zero =>
    rw [recover]
    simp only [Nat.pow_zero] at hv
    have hc := cuts (2*lo+1)
    cases e : ask (2*lo+1) <;> simp [e] at hc ⊢ <;> omega
  | succ d ih =>
    rw [recover]
    simp only [Nat.pow_succ] at hv
    apply ih <;> simp only [cuts] <;> split <;> omega

#print axioms compare
#print axioms recover_exact
end Address
