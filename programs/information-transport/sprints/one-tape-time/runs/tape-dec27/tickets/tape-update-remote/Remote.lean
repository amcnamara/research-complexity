import Std

/- A depth-limited tree of piece responses. The two discounted lists at
   each node separately have mass at most D in a common integer unit.
   The node may encode the entire history. The lists need not be disjoint,
   and their total mass may exceed D. -/
namespace Remote

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, r+1 => binom n (r+1) + binom n r

def volume (n : Nat) : Nat → Nat
  | 0 => binom n 0
  | r+1 => volume n r + binom n (r+1)

theorem empty_volume (r : Nat) : volume 0 r = 1 := by
  induction r with
  | zero => rfl
  | succ r ih => simp [volume, binom, ih]

theorem volume_step (n r : Nat) :
    volume (n+1) (r+1) = volume n (r+1) + volume n r := by
  induction r with
  | zero => simp [volume, binom, Nat.add_assoc]
  | succ r ih =>
    rw [volume, ih, binom]
    simp only [volume]
    omega

structure Edge where
  weight : Nat
  charge : Nat
  dest : Nat

def mass : List Edge → Nat
  | [] => 0
  | e :: es => e.weight + mass es

/-- Undo the individual discount unless that would exceed the budget. -/
def branch (f : Nat → Nat → Nat) (k : Nat) : List Edge → Nat
  | [] => 0
  | e :: es =>
    (if e.charge ≤ k then e.weight * 2^e.charge * f (k-e.charge) e.dest else 0)
    + branch f k es

theorem branch_bound {f : Nat → Nat → Nat} {c : Nat}
    (h : ∀ k x, f k x ≤ c * 2^k) (k : Nat) (es : List Edge) :
    branch f k es ≤ mass es * (c * 2^k) := by
  induction es with
  | nil => simp [branch, mass]
  | cons e es ih =>
    rw [branch, mass, Nat.add_mul]
    apply Nat.add_le_add _ ih
    split
    next hk =>
      refine Nat.le_trans (Nat.mul_le_mul_left _ (h _ _)) (Nat.le_of_eq ?_)
      calc
        _ = e.weight * (c * (2^e.charge * 2^(k-e.charge))) := by ac_rfl
        _ = _ := by rw [← Nat.pow_add, Nat.add_sub_of_le hk]
    next => exact Nat.zero_le _

abbrev Rows := Nat → Bool → List Edge

def score (row : Rows) (accept : Nat → Bool) : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, x => if accept x then 1 else 0
  | n+1, 0, k, x => branch (score row accept n 0) k (row x false)
  | n+1, b+1, k, x =>
    branch (score row accept n (b+1)) k (row x false) +
    branch (score row accept n b) k (row x true)

/-- Any fixed sample table, with at most n pieces, b reports and charge k.
    Divide the left side by D^n to get the undiscounted score. -/
theorem score_bound (row : Rows) (accept : Nat → Bool) (D : Nat)
    (h : ∀ x flag, mass (row x flag) ≤ D) (n b k x : Nat) :
    score row accept n b k x ≤ D^n * volume n b * 2^k := by
  induction n generalizing b k x with
  | zero =>
    simp only [score, empty_volume, Nat.pow_zero, Nat.one_mul]
    split
    · exact Nat.two_pow_pos k
    · exact Nat.zero_le _
  | succ n ih =>
    have one (flag : Bool) (r : Nat) :
        branch (score row accept n r) k (row x flag)
          ≤ D^(n+1) * volume n r * 2^k := by
      refine Nat.le_trans (branch_bound (ih r) _ _) ?_
      refine Nat.le_trans (Nat.mul_le_mul_right _ (h x flag)) (Nat.le_of_eq ?_)
      rw [Nat.pow_succ]
      ac_rfl
    cases b with
    | zero =>
      rw [score]
      simpa [volume, binom] using one false 0
    | succ b =>
      rw [score, volume_step, Nat.mul_add, Nat.add_mul]
      exact Nat.add_le_add (one false (b+1)) (one true b)

/-- Compensation for earlier stopping and unused charge in the probability chain.
    Each piece already divided the score by 2 and by its individual discount. -/
theorem rescale (j k n cap : Nat) (hj : j ≤ n) (hk : k ≤ cap) :
    2^j * 2^k * 2^(n+cap-(j+k)) = (2:Nat)^(n+cap) := by
  rw [← Nat.pow_add, ← Nat.pow_add, Nat.add_sub_of_le (Nat.add_le_add hj hk)]

#print axioms score_bound
#print axioms rescale

end Remote
