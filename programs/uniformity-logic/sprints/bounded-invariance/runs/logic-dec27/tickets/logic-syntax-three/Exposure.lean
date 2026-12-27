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

def rowValue (m h b n a s : Nat) :=
  m ^ (a-s) * h ^ s * b ^ (n-a)
def colValue (p b n v : Nat) := stake p b n v

-- a attempts, s different reserved columns, v columns with row hits.
-- Any matching has size at most a+s. A matching of size at least 4t
-- forces one large score on a word pair avoiding simultaneous hits.
theorem score_bound {m h b p n a s v t : Nat}
    (byPay : b ≤ p) (byMiss : b ≤ m) (paired : h*p = m*b)
    (sa : s ≤ a) (an : a ≤ n) (sv : s ≤ v) (vn : v ≤ n)
    (cover : 4*t ≤ a+s) :
    stake m b n t ≤ rowValue m h b n a s ∨
    stake m b n t ≤ colValue p b n v := by
  have product : stake m b (n+n) a =
      rowValue m h b n a s * colValue p b n s := by
    unfold stake rowValue colValue
    unfold stake
    rw [show n+n-a = (n-a)+(n-s)+s by omega,
        show m ^ a = m ^ (a-s) * m ^ s by
          rw [← Nat.pow_add, Nat.sub_add_cancel sa],
        Nat.pow_add, Nat.pow_add]
    have pair := congrArg (fun x : Nat => x ^ s) paired
    simp only [Nat.mul_pow] at pair
    calc
      _ = m ^ (a-s) * (m ^ s * b ^ s) *
          b ^ (n-a) * b ^ (n-s) := by ac_rfl
      _ = _ := by rw [← pair]; ac_rfl
  have lower : stake m b n t * stake m b n t ≤
      rowValue m h b n a s * colValue p b n v := by
    calc
      _ = stake m b (n+n) (t+t) := by
        unfold stake
        rw [show n+n-(t+t) = (n-t)+(n-t) by omega, Nat.pow_add, Nat.pow_add]
        ac_rfl
      _ ≤ stake m b (n+n) a := stake_mono byMiss (by omega) (by omega)
      _ ≤ _ := by
        rw [product]
        exact Nat.mul_le_mul_left _ (stake_mono byPay sv vn)
  by_cases h : stake m b n t ≤ rowValue m h b n a s
  · exact Or.inl h
  · exact Or.inr (Nat.le_of_mul_le_mul_left
      (Nat.le_trans lower (Nat.mul_le_mul_right _ (Nat.le_of_not_ge h))) (by omega))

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
  exact score_bound byPay byMiss (local_sums w).2.2 sa an sv vn cover

-- Integer weights for unequal degrees. At least r of k row letters
-- succeed and at least k-c of k column letters are forbidden.
def den (k r c : Nat) := r*c + (k-r)*k

theorem dense_factors {k r c g l : Nat}
    (rg : r ≤ g) (gk : g ≤ k) (lc : l ≤ c) (ck : c ≤ k) :
    let L := den k r c
    let M := k*k*c
    let H := k*c*c
    let B := L*c
    let P := k*L
    L + r*(k-c) = k*k ∧ B ≤ P ∧ B ≤ M ∧ H*P = M*B ∧
    g*H + (k-g)*M ≤ k*B ∧ l*P ≤ k*B := by
  have eq : den k r c + r*(k-c) = k*k := by
    unfold den
    rw [Nat.add_right_comm, ← Nat.mul_add, Nat.add_sub_of_le ck,
        ← Nat.add_mul, Nat.add_sub_of_le (Nat.le_trans rg gk)]
  have cmp : g*c + (k-g)*k ≤ den k r c := by
    have idem : den k g c + g*(k-c) = k*k := by
      unfold den
      rw [Nat.add_right_comm, ← Nat.mul_add, Nat.add_sub_of_le ck,
          ← Nat.add_mul, Nat.add_sub_of_le gk]
    have := Nat.mul_le_mul_right (k-c) rg
    change den k g c ≤ den k r c
    omega
  dsimp only
  refine ⟨eq, ?_, Nat.mul_le_mul_right c (by omega), ?_, ?_, ?_⟩
  · rw [Nat.mul_comm k]
    exact Nat.mul_le_mul_left _ ck
  · ac_rfl
  · calc
      _ = k*((g*c + (k-g)*k)*c) := by
        rw [Nat.add_mul, Nat.mul_add]
        congr 1 <;> ac_rfl
      _ ≤ _ := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ cmp)
  · exact Nat.le_trans (Nat.mul_le_mul_right _ lc) (Nat.le_of_eq (by ac_rfl))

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

#print axioms dense_factors
#print axioms score_bound
#print axioms local_sums
#print axioms large_score
#print axioms tail_bound

end PrefixPairs
