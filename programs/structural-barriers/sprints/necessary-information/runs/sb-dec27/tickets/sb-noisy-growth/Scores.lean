import Small
import Mathlib.Tactic.Positivity

/-! One matched edge can have several occurrences on the same row.
The estimates may use the same trials for every occurrence and every edge.
A true row loses only if at least one estimate has a large deviation. -/

noncomputable section
namespace JointReport

variable {Ω E S : Type*} [Fintype Ω] (p : Law Ω)

def cost (b : Bool) : ℝ := if b then 1 else 0

/-- No independence assumption between occurrences. The empirical deviation
bound for each occurrence is a hypothesis, conditional on the past. -/
theorem loser [Fintype E] (size : Fintype.card E ≤ 100)
    (mean : E → ℝ) (est : Ω → E → ℝ) (bad : Ω → E → Bool)
    (accurate : ∀ r i, bad r i = false →
      mean i - 1/20 < est r i ∧ est r i < mean i + 1/20)
    (tail : ∀ i, avg p (fun r => cost (bad r i)) ≤ 1/100000)
    (low : ∃ j, mean j < 3/20) (pick : Ω → E)
    (least : ∀ r i, est r (pick r) ≤ est r i)
    (loss : Ω → Bool)
    (truth : ∀ r, loss r = true → 1/4 ≤ mean (pick r)) :
    avg p (fun r => cost (loss r)) ≤ 1/1000 := by
  have cover (r : Ω) : cost (loss r) ≤ ∑ i, cost (bad r i) := by
    have nn (i : E) (_ : i ∈ Finset.univ) : 0 ≤ cost (bad r i) := by
      unfold cost
      split <;> norm_num
    cases h : loss r with
    | false => exact Finset.sum_nonneg nn
    | true =>
      have miss : ∃ i, bad r i = true := by
        by_contra hn
        have good (i : E) := accurate r i (Bool.eq_false_iff.mpr (fun b => hn ⟨i, b⟩))
        obtain ⟨j, hj⟩ := low
        linarith only [hj, truth r h, least r j, (good j).2, (good (pick r)).1]
      obtain ⟨i, hi⟩ := miss
      have bound := Finset.single_le_sum nn (Finset.mem_univ i)
      rw [hi] at bound
      exact bound
  refine (mono p cover).trans ?_
  have comm : avg p (fun r => ∑ i, cost (bad r i)) =
      ∑ i, avg p (fun r => cost (bad r i)) := by
    simp only [avg, Finset.mul_sum]
    exact Finset.sum_comm
  rw [comm]
  refine (Finset.sum_le_sum (s := Finset.univ) fun i _ => tail i).trans ?_
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  have hn : (Fintype.card E : ℝ) ≤ 100 := by exact_mod_cast size
  linarith

def φ (h : ℤ) : ℝ := (199 / 200 : ℝ)^h

def inc (loss : Bool) : ℤ := if loss then -100 else 1

lemma posφ (h : ℤ) : 0 < φ h := zpow_pos (by norm_num : (0:ℝ) < 199/200) h

lemma charge (h : ℤ) (loss : Bool) :
    φ (h + inc loss) ≤ φ h * (199/200 + 2 * cost loss) := by
  unfold φ
  rw [zpow_add₀ (by norm_num : (199/200:ℝ) ≠ 0)]
  apply mul_le_mul_of_nonneg_left _ (posφ h).le
  cases loss <;> norm_num [inc, cost]

lemma oneStep (h : ℤ) (loss : Ω → Bool)
    (tail : avg p (fun r => cost (loss r)) ≤ 1/1000) :
    avg p (fun r => φ (h + inc (loss r))) ≤ φ h := by
  refine (mono p (fun r => charge h (loss r))).trans ?_
  rw [scale, plus, const, scale]
  exact mul_le_of_le_one_right (posφ h).le (by linarith)

-- The recursion for finite histories follows the earlier PairScores estimate.
def iterate (stepFn : S → Ω → S) (g : S → ℝ) : ℕ → S → ℝ
  | 0, s => g s
  | k+1, s => avg p fun r => iterate stepFn g k (stepFn s r)

def Tracks (stepFn : S → Ω → S) (h : S → ℤ) : Prop :=
  ∀ s, (∀ r, h (stepFn s r) = h s) ∨
    (0 < h s ∧ ∃ loss : Ω → Bool,
      avg p (fun r => cost (loss r)) ≤ 1/1000 ∧
      ∀ r, h (stepFn s r) = h s + inc (loss r))

def lost (h : S → ℤ) (s : S) : ℝ := if h s ≤ 0 then 1 else 0

lemma stopped (stepFn : S → Ω → S) (h : S → ℤ) (ok : Tracks p stepFn h) :
    ∀ k s, iterate p stepFn (lost h) k s ≤ φ (h s) := by
  intro k
  induction k with
  | zero =>
    intro s
    simp only [iterate, lost]
    split
    next hx =>
      have h₀ : (0:ℝ) < 199/200 := by norm_num
      exact one_le_zpow_of_nonpos₀ h₀ (by norm_num) hx
    next => exact (posφ _).le
  | succ k ih =>
    intro s
    refine (mono p (fun r => ih (stepFn s r))).trans ?_
    rcases ok s with idle | ⟨_, loss, tail, update⟩
    · simp only [idle, const, le_refl]
    · simp only [update]
      exact oneStep p (h s) loss tail

theorem survival (stepFn : S → Ω → S) (h : S → ℤ)
    (ok : Tracks p stepFn h) (s : S) (initial : h s = 4000) (k : ℕ) :
    iterate p stepFn (lost h) k s < 1/1000000 := by
  refine lt_of_le_of_lt (stopped p stepFn h ok k s) ?_
  rw [initial]
  have bound : (199/200:ℝ)^(200:ℕ) ≤ 1/2 := by norm_num
  have hpow := pow_le_pow_left₀ (by positivity) bound 20
  rw [← pow_mul] at hpow
  change (199/200:ℝ)^((4000:ℕ):ℤ) < 1/1000000
  rw [zpow_natCast]
  exact lt_of_le_of_lt hpow (by norm_num)

#print axioms loser
#print axioms oneStep
#print axioms survival
end JointReport
