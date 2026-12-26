import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace NativeRandom

/- The Bernoulli experiment on a fixed graph. At j hits and n draws
   remaining, average the terminal payoff over independent draws. -/
def avg (p : ℚ) (f : ℕ → ℚ) : ℕ → ℕ → ℚ
  | 0, j => f j
  | n + 1, j => (1 - p) * avg p f n j + p * avg p f n (j + 1)

theorem secondMoment (p : ℚ) (hp : 0 ≤ p) (h1 : p ≤ 1)
    (f : ℕ → ℚ) (z : ℚ) (pay : ∀ j, 625 * f j ≤ ((j : ℚ) - z)^2)
    (n j : ℕ) :
    625 * avg p f n j ≤ (j + (n : ℚ) * p - z)^2 + n * p * (1 - p) := by
  induction n generalizing j with
  | zero => simpa [avg] using pay j
  | succ n ih =>
    rw [avg]
    have step := add_le_add
      (mul_le_mul_of_nonneg_left (ih j) (sub_nonneg.mpr h1))
      (mul_le_mul_of_nonneg_left (ih (j + 1)) hp)
    push_cast at step ⊢
    calc
      _ = (1 - p) * (625 * avg p f n j) + p * (625 * avg p f n (j + 1)) := by ring
      _ ≤ _ := step
      _ = _ := by ring

def errorBit (high : Bool) (j : ℕ) : ℚ :=
  if decide (250 ≤ j) = high then 0 else 1

theorem reader (p : ℚ) (hp : 0 ≤ p) (h1 : p ≤ 1)
    (high : Bool) (lowGap : high = false → 25 * p ≤ 9)
    (highGap : high = true → 11 ≤ 25 * p) :
    avg p (errorBit high) 625 0 ≤ 1/4 := by
  have pay (j : ℕ) : 625 * errorBit high j ≤ ((j : ℚ) - 625 * p)^2 := by
    by_cases more : 250 ≤ j
    · have j' : (250 : ℚ) ≤ j := by exact_mod_cast more
      cases high with
      | true =>
        simp [errorBit, more, sq_nonneg]
      | false =>
        have h : 25 ≤ (j : ℚ) - 625 * p := by linarith [lowGap rfl]
        simp only [errorBit, more, decide_true, Bool.true_eq_false, ↓reduceIte, mul_one]
        nlinarith
    · have j' : (j : ℚ) ≤ 250 := by exact_mod_cast Nat.le_of_not_ge more
      cases high with
      | false =>
        simp [errorBit, more, sq_nonneg]
      | true =>
        have h : (j : ℚ) - 625 * p ≤ -25 := by linarith [highGap rfl]
        simp only [errorBit, more, decide_false, Bool.false_eq_true, ↓reduceIte, mul_one]
        nlinarith
  have h := secondMoment p hp h1 (errorBit high) (625 * p) pay 625 0
  norm_num only [Nat.cast_ofNat, Nat.cast_zero, zero_add, sub_self, zero_pow,
    OfNat.ofNat_ne_zero, not_false_eq_true] at h
  nlinarith [sq_nonneg (2 * p - 1)]

/- (3) with integer variables. The last term of each row is the net
   increase per visit, including the enabling position. -/
theorem rows (m q a b d z : ℤ) (hq : 1 ≤ q) (hd : 0 ≤ d)
    (hz : 0 ≤ z) (room : z * (d+1) ≤ b-m-1) :
    q*a + 1 ≤ q*a + 1 + z*(q*(d+1)-1) ∧
    q*a + 1 + z*(q*(d+1)-1) ≤ b*q - (q*(m+1-a)-1) := by
  constructor
  · have inc : 0 ≤ q*(d+1)-1 := by nlinarith
    exact le_add_of_nonneg_right (mul_nonneg hz inc)
  · linarith [mul_le_mul_of_nonneg_left room (show 0 ≤ q by omega)]

theorem interior (a M q C W e : ℤ) (small : q < M) (big : 1 < M)
    (yes : 0 ≤ q*a) (deficit : 0 < e)
    (lo : C + M*(q*a + 1) ≤ W) (hi : W ≤ C + M*(M-e)) :
    C + q*(a+1) < W ∧ W < C + M*M-e := by
  constructor
  · linarith [mul_nonneg (show 0 ≤ M-1 by omega) yes]
  · linarith [mul_pos (show 0 < M-1 by omega) deficit]

/- (4) uses only a locally ordered bit. Off the tied level the
   implementation of that bit in a cut need not have the intended value. -/
theorem refine (v w c d : ℤ) (ordered : v ≤ w) (one : c ≤ 1)
    (zero : 0 ≤ d) (ties : v = w → c ≤ d) :
    2*v + c ≤ 2*w + d := by omega

theorem oddCut (v w c : ℤ) (bit : 0 ≤ c ∧ c ≤ 1) (localBit : Prop)
    (atLevel : v = w → (localBit ↔ c = 1)) :
    2*w + 1 ≤ 2*v + c ↔ w + 1 ≤ v ∨ (w ≤ v ∧ localBit) := by
  by_cases eq : v = w
  · rw [atLevel eq]
    omega
  · rcases lt_or_gt_of_ne eq with h|h
    · simp [show ¬ w ≤ v by omega, show ¬ w + 1 ≤ v by omega]; omega
    · simp [show w + 1 ≤ v by omega]; omega

theorem actualLoss (v w bx by' : ℤ) (weight : v = w)
    (terminal : bx = 1) (initial : by' = 0) :
    (2*v + (1-bx)) - (2*w + (1-by')) = -1 := by omega

/- Same replies on two graphs with different labels force one error
   per seed in the selected subfamily. No equiprobability hypothesis. -/
theorem commonReplies {ι : Type} (S : Finset ι) (μ : ι → ℚ)
    (nonneg : ∀ i, 0 ≤ μ i) (retained : ι → Bool) (x y : ι → ℤ) (a b : ℤ)
    (diff : a ≠ b) (same : ∀ i, retained i = true → x i = y i)
    (errX : (∑ i ∈ S, if x i = a then 0 else μ i) ≤ 1/3)
    (errY : (∑ i ∈ S, if y i = b then 0 else μ i) ≤ 1/3) :
    (∑ i ∈ S, if retained i then μ i else 0) ≤ 2/3 := by
  have h := add_le_add errX errY
  rw [← Finset.sum_add_distrib] at h
  refine le_trans (Finset.sum_le_sum ?_) (h.trans (by norm_num))
  intro i _
  have hn := nonneg i
  by_cases mem : retained i = true
  · simp only [mem, same i mem, ↓reduceIte]
    split_ifs <;> first | omega | linarith
  · rw [if_neg mem]
    split_ifs <;> linarith

#print axioms NativeRandom.secondMoment
#print axioms NativeRandom.reader
#print axioms NativeRandom.rows
#print axioms NativeRandom.interior
#print axioms NativeRandom.refine
#print axioms NativeRandom.oddCut
#print axioms NativeRandom.actualLoss
#print axioms NativeRandom.commonReplies
end NativeRandom
