import Std

/- Two streams, marked pairs of prefixes. The row scan tries one
   unused column and pays less when the predicted row block is seen.
   The column scan pays more for each column with a successful row
   prediction, and zero at a simultaneous hit. k = w + 1 choices.
   These lemmas are integer versions of the two counting estimates. -/
namespace PrefixPairs

def base (w : Nat) := w * (w+2)
def miss (w : Nat) := (w+1) * (w+1)
def hit (w : Nat) := w * (w+1)
def pay (w : Nat) := (w+1) * (w+2)

theorem local_sums (w : Nat) :
    hit w + w * miss w = (w+1) * base w ∧
    0 + w * pay w = (w+1) * base w ∧
    hit w * pay w = miss w * base w := by
  unfold hit pay miss base
  constructor
  · rw [← Nat.mul_assoc, Nat.add_comm, ← Nat.mul_succ,
        show (w+1).succ = w+2 by rfl]
    ac_rfl
  constructor
  · rw [Nat.zero_add]
    ac_rfl
  · ac_rfl

-- t boosted positions in a string of n.
def stake (x y n t : Nat) := x ^ t * y ^ (n-t)

theorem stake_mono {x y n a b : Nat} (h : y ≤ x)
    (ab : a ≤ b) (bn : b ≤ n) :
    stake x y n a ≤ stake x y n b := by
  unfold stake
  rw [show n-a = (b-a)+(n-b) by omega, Nat.pow_add,
      show x^b = x^a * x^(b-a) by rw [← Nat.pow_add, Nat.add_sub_of_le ab]]
  rw [← Nat.mul_assoc]
  exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h _))

def rowScore (w n a s : Nat) :=
  miss w ^ (a-s) * hit w ^ s * base w ^ (n-a)
def colScore (w n v : Nat) := stake (pay w) (base w) n v

-- a attempts, s different reserved columns, v columns with row hits.
-- Any matching has size at most a+s. A matching of size at least 4t
-- forces one large score on a word pair avoiding simultaneous hits.
theorem large_score {w n a s v t : Nat}
    (sa : s ≤ a) (an : a ≤ n) (sv : s ≤ v) (vn : v ≤ n)
    (cover : 4*t ≤ a+s) :
    stake (miss w) (base w) n t ≤ rowScore w n a s ∨
    stake (miss w) (base w) n t ≤ colScore w n v := by
  have byPay : base w ≤ pay w := Nat.mul_le_mul_right _ (by omega)
  have byMiss : base w ≤ miss w := by
    unfold base miss
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one, Nat.mul_two]
    omega
  have product : stake (miss w) (base w) (n+n) a =
      rowScore w n a s * colScore w n s := by
    unfold stake rowScore colScore
    unfold stake
    rw [show n+n-a = (n-a)+(n-s)+s by omega,
        show miss w ^ a = miss w ^ (a-s) * miss w ^ s by
          rw [← Nat.pow_add, Nat.sub_add_cancel sa],
        Nat.pow_add, Nat.pow_add]
    have pair := congrArg (fun x : Nat => x ^ s) (local_sums w).2.2
    simp only [Nat.mul_pow] at pair
    calc
      _ = miss w ^ (a-s) * (miss w ^ s * base w ^ s) *
          base w ^ (n-a) * base w ^ (n-s) := by ac_rfl
      _ = _ := by rw [← pair]; ac_rfl
  have lower : stake (miss w) (base w) n t * stake (miss w) (base w) n t ≤
      rowScore w n a s * colScore w n v := by
    calc
      _ = stake (miss w) (base w) (n+n) (t+t) := by
        unfold stake
        rw [show n+n-(t+t) = (n-t)+(n-t) by omega, Nat.pow_add, Nat.pow_add]
        ac_rfl
      _ ≤ stake (miss w) (base w) (n+n) a := stake_mono byMiss (by omega) (by omega)
      _ ≤ _ := by
        rw [product]
        exact Nat.mul_le_mul_left _ (stake_mono byPay sv vn)
  by_cases h : stake (miss w) (base w) n t ≤ rowScore w n a s
  · exact Or.inl h
  · exact Or.inr (Nat.le_of_mul_le_mul_left
      (Nat.le_trans lower (Nat.mul_le_mul_right _ (Nat.le_of_not_ge h))) (by omega))

variable {α : Type}

-- Each child is an edge weight and its successor. Markings and
-- predictions can use the entire earlier sequence, encoded in α.
def tails (children : α → List (Nat × α)) (threshold : Nat) :
    Nat → Nat → α → Nat
  | 0, p, _ => if threshold ≤ p then 1 else 0
  | n+1, p, x => ((children x).map (fun e =>
      tails children threshold n (p*e.1) e.2)).sum

theorem tail_bound (children : α → List (Nat × α)) (limit : Nat)
    (budget : ∀ x, ((children x).map Prod.fst).sum ≤ limit)
    (threshold n p : Nat) (x : α) :
    threshold * tails children threshold n p x ≤ p * limit ^ n := by
  induction n generalizing p x with
  | zero => simp only [tails, Nat.pow_zero, Nat.mul_one]; split <;> simp_all
  | succ n ih =>
    have sumBound (l : List (Nat × α)) :
        threshold * (l.map (fun e =>
          tails children threshold n (p*e.1) e.2)).sum ≤
          p * (l.map Prod.fst).sum * limit ^ n := by
      induction l with
      | nil => simp
      | cons e t rec =>
        simp only [List.map_cons, List.sum_cons, Nat.mul_add, Nat.add_mul]
        exact Nat.add_le_add (ih (p*e.1) e.2) rec
    rw [tails, Nat.pow_succ', ← Nat.mul_assoc]
    exact Nat.le_trans (sumBound (children x))
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (budget x)))

#print axioms local_sums
#print axioms large_score
#print axioms tail_bound

end PrefixPairs
