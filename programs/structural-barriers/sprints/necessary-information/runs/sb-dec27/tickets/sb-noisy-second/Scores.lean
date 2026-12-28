import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! One fresh sample per round. The state may contain the entire history.
The first estimate tracks a single true row, the second the total score. -/
noncomputable section
namespace PairScores

variable {Ω S : Type*} [Fintype Ω]

structure Law (Ω : Type*) [Fintype Ω] where
  wt : Ω → ℝ
  pos : ∀ r, 0 ≤ wt r
  mass : ∑ r, wt r = 1

variable (p : Law Ω)

def avg (f : Ω → ℝ) : ℝ := ∑ r, p.wt r * f r

lemma mono {f g : Ω → ℝ} (h : ∀ r, f r ≤ g r) : avg p f ≤ avg p g :=
  Finset.sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (h r) (p.pos r)

lemma const (a : ℝ) : avg p (fun _ => a) = a := by
  rw [avg, ← Finset.sum_mul, p.mass, one_mul]

lemma scale (a : ℝ) (f : Ω → ℝ) :
    avg p (fun r => a * f r) = a * avg p f := by
  simp only [avg, Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ _ => mul_left_comm ..

lemma plus (f g : Ω → ℝ) :
    avg p (fun r => f r + g r) = avg p f + avg p g := by
  simp [avg, mul_add, Finset.sum_add_distrib]

lemma minus (f g : Ω → ℝ) :
    avg p (fun r => f r - g r) = avg p f - avg p g := by
  simp [avg, mul_sub, Finset.sum_sub_distrib]

def hit (a b : Bool) : ℝ := if a = b then 0 else 1

def dist (a b : Ω → Bool) := avg p fun r => hit (a r) (b r)

def inc (a b msg : Bool) : ℤ :=
  if a = b then 0 else if a = msg then 1 else -2

def φ (h : ℤ) : ℝ := (4 / 5 : ℝ) ^ h

lemma posφ (h : ℤ) : 0 < φ h := zpow_pos (by norm_num : 0 < (4/5 : ℝ)) h

lemma multiplier (h : ℤ) (a b m : Bool) :
    φ (h + inc a b m) ≤ φ h * (1 - (1/5)*hit a b + (61/80)*hit a m) := by
  unfold φ
  rw [zpow_add₀ (by norm_num : (4/5 : ℝ) ≠ 0)]
  apply mul_le_mul_of_nonneg_left _ (posφ h).le
  cases a <;> cases b <;> cases m <;> norm_num [inc, hit]

lemma rowStep (h : ℤ) (a b m : Ω → Bool)
    (far : 1/4 ≤ dist p a b) (near : dist p a m ≤ 6/100) :
    avg p (fun r => φ (h + inc (a r) (b r) (m r))) ≤ φ h := by
  refine (mono p (fun r => multiplier h (a r) (b r) (m r))).trans ?_
  rw [scale, plus, minus, const, scale, scale]
  unfold dist at far near
  exact mul_le_of_le_one_right (posφ h).le (by linarith)

def iterate (step : S → Ω → S) (g : S → ℝ) : ℕ → S → ℝ
  | 0, s => g s
  | k+1, s => avg p fun r => iterate step g k (step s r)

lemma upper (step : S → Ω → S) (g u : S → ℝ) (base : ∀ s, g s ≤ u s)
    (drift : ∀ s, avg p (fun r => u (step s r)) ≤ u s) :
    ∀ k s, iterate p step g k s ≤ u s := by
  intro k
  induction k with
  | zero => exact base
  | succ k ih =>
    intro s
    exact (mono p (fun r => ih (step s r))).trans (drift s)

/-- The choice of pair and bit function is made before the sample.
    In frozen, unpaired or padded rounds the score stays fixed. -/
def Tracks (step : S → Ω → S) (score : S → ℤ) : Prop :=
  ∀ s, (∀ r, score (step s r) = score s) ∨
    (0 < score s ∧ ∃ a b m : Ω → Bool,
      1/4 ≤ dist p a b ∧ dist p a m ≤ 6/100 ∧
      ∀ r, score (step s r) = score s + inc (a r) (b r) (m r))

def lost (score : S → ℤ) (s : S) : ℝ := if score s ≤ 0 then 1 else 0

theorem survival (step : S → Ω → S) (score : S → ℤ)
    (h : Tracks p step score) (s : S) (start : score s = 64) (k : ℕ) :
    iterate p step (lost score) k s < 1/1000000 := by
  have dom : ∀ x, lost score x ≤ φ (score x) := by
    intro x
    unfold lost
    split
    next hx =>
      have h₀ : (0:ℝ) < 4/5 := by norm_num
      exact one_le_zpow_of_nonpos₀ h₀ (by norm_num) hx
    next => exact (posφ _).le
  have drift : ∀ x, avg p (fun r => φ (score (step x r))) ≤ φ (score x) := by
    intro x
    rcases h x with idle | ⟨_, a, b, m, far, near, update⟩
    · simp only [idle, const, le_refl]
    · simp only [update]
      exact rowStep p _ a b m far near
  refine lt_of_le_of_lt (upper p step (lost score) (fun x => φ (score x)) dom drift k s) ?_
  rw [start]
  norm_num [φ]

#print axioms rowStep
#print axioms survival

/-- All pairs are evaluated on the same sample. -/
lemma paidStep {t : ℕ} (a b : Fin t → Ω → Bool)
    (far : ∀ i, 1/4 ≤ dist p (a i) (b i)) (cost : ℝ) :
    avg p (fun r => cost - ∑ i, hit (a i r) (b i r)) ≤ cost - t / 4 := by
  have lin : avg p (fun r => ∑ i, hit (a i r) (b i r)) =
      ∑ i, dist p (a i) (b i) := by
    simp only [avg, dist, Finset.mul_sum]
    exact Finset.sum_comm
  rw [minus, const, lin]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => far i)
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  linarith

def bit (live : S → Bool) (s : S) : ℝ := if live s then 1 else 0

/-- For the matching protocol use the sum of all scores plus n as capital. -/
structure Pays (step : S → Ω → S) (live : S → Bool) (capital : S → ℝ)
    (t : ℕ) : Prop where
  balance : ∀ s, 0 ≤ capital s
  padded : ∀ s, live s = false → ∀ r, step s r = s
  paid : ∀ s, live s = true → ∃ a b : Fin t → Ω → Bool,
    (∀ i, 1/4 ≤ dist p (a i) (b i)) ∧
    ∀ r, capital (step s r) = capital s - ∑ i, hit (a i r) (b i r)

theorem costBound {step : S → Ω → S} {live : S → Bool}
    {capital : S → ℝ} {t : ℕ} (h : Pays p step live capital t) :
    ∀ (k : ℕ) s, ((k : ℝ) * t / 4) * iterate p step (bit live) k s ≤ capital s := by
  have noRevival : ∀ k s, iterate p step (bit live) k s ≤ bit live s := by
    refine upper p step _ _ (fun _ => le_rfl) ?_
    intro s
    cases e : live s with
    | false => simp only [h.padded s e, const, le_refl]
    | true =>
      refine (mono p (g := fun _ => 1) (fun r => ?_)).trans ?_
      · unfold bit
        split <;> norm_num
      · simp [const, bit, e]
  intro k
  induction k with
  | zero =>
    intro s
    simpa using h.balance s
  | succ k ih =>
    intro s
    have dec : avg p (fun r => capital (step s r)) ≤
        capital s - (t / 4 : ℝ) * bit live s := by
      cases e : live s with
      | false => simp [h.padded s e, bit, e, const]
      | true =>
        obtain ⟨a, b, far, change⟩ := h.paid s e
        simp only [bit, e, if_true, mul_one, change]
        exact paidStep p a b far (capital s)
    have prev := (mono p (fun r => ih (step s r))).trans dec
    rw [scale] at prev
    have extra := mul_le_mul_of_nonneg_left (noRevival (k+1) s)
      (show (0:ℝ) ≤ t / 4 by positivity)
    rw [iterate] at extra ⊢
    push_cast
    linarith only [prev, extra]

theorem cap {step : S → Ω → S} {live : S → Bool}
    {capital : S → ℝ} {t : ℕ} (h : Pays p step live capital t)
    (s : S) (n L : ℕ) (hn : 0 < n) (start : capital s = 65 * n)
    (hlen : 26000000 * n ≤ L * t) :
    iterate p step (bit live) L s ≤ 1/100000 := by
  have len : (26000000:ℝ) * n ≤ (L:ℝ) * t := by exact_mod_cast hlen
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have price := costBound p h L s
  rw [start] at price
  apply le_of_mul_le_mul_left _ (show (0:ℝ) < (L:ℝ) * t / 4 by linarith)
  linarith

#print axioms paidStep
#print axioms costBound
#print axioms cap

end PairScores
