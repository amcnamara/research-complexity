import Mathlib.Data.Nat.Choose.Basic

/-! Records of comparisons on a cone boundary. A non-forced tie
costs one remaining tie position, a sign costs one strict position.
The weights have already been divided by the smallest residual weight. -/

namespace JoinPacking

def budget (n q : ℕ) : ℕ := 2 ^ n * (n + q).choose q

theorem step (n q : ℕ) :
    budget (n+1) (q+1) = 2 * budget n (q+1) + budget (n+1) q := by
  unfold budget
  rw [show n+1+(q+1) = (n+1+q)+1 by omega, Nat.choose_succ_succ', Nat.mul_add,
    show n+1+q = n+(q+1) by omega, Nat.pow_succ]
  simp only [Nat.add_succ, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm,
    Nat.add_comm, Nat.add_left_comm, Nat.add_assoc]

theorem growth (n q : ℕ) : 2 * budget n q ≤ budget (n+1) q := by
  cases q with
  | zero => simp [budget, Nat.pow_succ, Nat.mul_comm]
  | succ q => rw [step]; omega

/-- After the tie subspace has lost contact with the interior, every branch
is allowed to have both strict signs and a non-forced tie. -/
inductive After : ℕ → ℕ → ℕ → Prop
  | zero {q w} : w ≤ 1 → After 0 q w
  | empty {n q} : After n q 0
  | leaf {n w} : w ≤ 2^n → After n 0 w
  | binary {n a b} : After n 0 a → After n 0 b → After (n+1) 0 (a+b)
  | split {n q a b c} : After n (q+1) a → After n (q+1) b → After (n+1) q c →
      After (n+1) (q+1) (a+b+c)

theorem after_bound {n q w} (t : After n q w) : w ≤ budget n q := by
  induction t with
  | zero h => simpa [budget] using h
  | empty => exact Nat.zero_le _
  | leaf h => simpa [budget] using h
  | @binary n a b _ _ ha hb => have := growth n 0; omega
  | split _ _ _ ha hb hc => rw [step]; omega

/-- Before first contact, q+1 independent ties remain. At contact the
two strict sides cannot both occur. Empty children allow early termination. -/
inductive Before : ℕ → ℕ → ℕ → Prop
  | zero {q w} : w ≤ 1 → Before 0 q w
  | empty {n q} : Before n q 0
  | binary {n a b} : Before n 0 a → Before n 0 b → Before (n+1) 0 (a+b)
  | split {n q a b c} : Before n (q+1) a → Before n (q+1) b → Before (n+1) q c →
      Before (n+1) (q+1) (a+b+c)
  | contact {n q a c} : Before n q a → After (n+1) q c → Before (n+1) q (a+c)

theorem before_bound {n q w} (t : Before n q w) : w < 2 * budget n q := by
  induction t with
  | zero h => simp [budget]; omega
  | @empty n q =>
    have : 0 < budget n q := Nat.mul_pos (by exact Nat.pow_pos (by decide))
      (Nat.choose_pos (by omega))
    omega
  | @binary n a b _ _ ha hb => have := growth n 0; omega
  | split _ _ _ ha hb hc => rw [step]; omega
  | @contact n q a c _ post ha =>
    have := after_bound post
    have := growth n q
    omega

/-- For vertices without weights, the one tie completing contact
identifies a single face, regardless of how many signs are left. -/
inductive Vertices : ℕ → ℕ → Prop
  | terminal {n w} : w ≤ 1 → Vertices n w
  | split {n a b} : Vertices n a → Vertices n b → Vertices (n+1) (a+b)
  | contact {n a} : Vertices n a → Vertices (n+1) (a+1)

theorem vertex_bound {n w} (t : Vertices n w) : w ≤ 2^n := by
  induction t with
  | terminal h => exact h.trans (Nat.pow_pos (by decide))
  | split _ _ ha hb => rw [Nat.pow_succ]; omega
  | @contact n a _ ha =>
    have : 0 < 2^n := Nat.pow_pos (by decide)
    rw [Nat.pow_succ]
    omega

#print axioms after_bound
#print axioms before_bound
#print axioms vertex_bound
end JoinPacking
