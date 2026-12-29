import Cap

/- Individual capped off-diagonal cells and the sum over all random
   representatives of all cuts. The representative matrices may differ
   in dimension. Their weights need not sum to one. -/

open Matrix Finset
namespace CappedRank
noncomputable section

variable {ι : Type} [Fintype ι] [DecidableEq ι]

def off (A : Matrix ι ι ℝ) (i j : ι) : ℝ :=
  if i = j then 0 else min 1 (A i j ^ 2)

def loss (A : Matrix ι ι ℝ) : ℝ := ∑ i, ∑ j, off A i j

lemma loss_nonneg (A : Matrix ι ι ℝ) : 0 ≤ loss A := by
  refine sum_nonneg fun i _ => sum_nonneg fun j _ => ?_
  unfold off
  split
  · exact le_rfl
  · exact le_min zero_le_one (sq_nonneg _)

/-- Equation (2). The coefficient 2 allows either entry to be arbitrarily large. -/
theorem individual (A : Matrix ι ι ℝ) (t : ι → ℝ)
    (ht : ∀ i, 0 ≤ t i) (hu : ∀ i, t i ≤ 1) (ha : ∀ i, t i ≤ |A i i|) :
    (∑ i, t i) ^ 2 ≤ (A.rank : ℝ) * ((∑ i, t i) + 2 * loss A) := by
  refine (capped A t ht ha).trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  have cell (i j : ι) : fee A t i j ≤
      (if i = j then t i else 0) + (off A i j + off A j i) := by
    unfold fee
    by_cases h : i = j
    · subst j
      simp only [off, if_true, add_zero]
      exact (min_le_left _ _).trans (mul_le_of_le_one_right (ht i) (hu i))
    · simp only [off, if_neg h, if_neg (Ne.symm h), zero_add]
      have h1 : t i * t j ≤ 1 :=
        (mul_le_of_le_one_right (ht i) (hu j)).trans (hu i)
      have ha' := sq_nonneg (A i j)
      have hb' := sq_nonneg (A j i)
      rcases le_total 1 (A i j ^ 2) with hi | hi
      · exact (min_le_left _ _).trans
          (h1.trans (le_add_of_le_of_nonneg (le_min le_rfl hi) (le_min zero_le_one hb')))
      rcases le_total 1 (A j i ^ 2) with hj | hj
      · exact (min_le_left _ _).trans
          (h1.trans (le_add_of_nonneg_of_le (le_min zero_le_one ha') (le_min le_rfl hj)))
      rw [min_eq_right hi, min_eq_right hj]
      exact (min_le_right _ _).trans (by linarith)
  calc
    _ ≤ ∑ i, ∑ j, ((if i = j then t i else 0) + (off A i j + off A j i)) :=
      sum_le_sum fun i _ => sum_le_sum fun j _ => cell i j
    _ = _ := by
      have rev : (∑ i, ∑ j, off A j i) = loss A := by rw [sum_comm]; rfl
      simp only [sum_add_distrib, sum_ite_eq, mem_univ, if_true, rev]
      unfold loss
      ring


variable {σ : Type} [Fintype σ]

/-- Sum the sampled inequalities in one step. For a draw s in a given
    stratum take p s equal to its draw probability times the target mass
    of one block. The natural number r s can bound every rank on its cut. -/
theorem aggregate (n r : σ → ℕ) (p : σ → ℝ)
    (A : ∀ s, Matrix (Fin (n s)) (Fin (n s)) ℝ) (t : ∀ s, Fin (n s) → ℝ)
    (hp : ∀ s, 0 ≤ p s) (hr : ∀ s, (A s).rank ≤ r s)
    (ht : ∀ s i, 0 ≤ t s i) (hu : ∀ s i, t s i ≤ 1)
    (ha : ∀ s i, t s i ≤ |A s i i|) :
    (∑ s, p s * ∑ i, t s i) ^ 2 ≤
      (∑ s, p s * r s) * ((∑ s, p s * ∑ i, t s i) + 2 * ∑ s, p s * loss (A s)) := by
  let T s := ∑ i, t s i
  let f s := p s * (r s : ℝ)
  let g s := p s * (T s + 2 * loss (A s))
  have posT (s) : 0 ≤ T s := sum_nonneg fun i _ => ht s i
  have posF (s) : 0 ≤ f s := mul_nonneg (hp s) (Nat.cast_nonneg _)
  have posE (s) : 0 ≤ T s + 2 * loss (A s) :=
    add_nonneg (posT s) (mul_nonneg (by norm_num) (loss_nonneg _))
  have posG (s) : 0 ≤ g s := mul_nonneg (hp s) (posE s)
  have term (s) : p s * T s ≤ √(f s * g s) := by
    have ub : T s ^ 2 ≤ (r s : ℝ) * (T s + 2 * loss (A s)) :=
      (individual (A s) (t s) (ht s) (hu s) (ha s)).trans
        (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (hr s)) (posE s))
    apply Real.le_sqrt_of_sq_le
    rw [mul_pow]
    exact (mul_le_mul_of_nonneg_left ub (sq_nonneg _)).trans
      (le_of_eq (by unfold f g; ring))
  calc
    _ ≤ (∑ s, √(f s * g s)) ^ 2 :=
      pow_le_pow_left₀ (sum_nonneg fun s _ => mul_nonneg (hp s) (posT s))
        (sum_le_sum fun s _ => term s) _
    _ ≤ (∑ s, f s) * ∑ s, g s :=
      sum_sq_le_sum_mul_sum_of_sq_eq_mul univ (fun s _ => posF s)
        (fun s _ => posG s) (fun s _ => Real.sq_sqrt (mul_nonneg (posF s) (posG s)))
    _ = _ := by
      unfold f g T
      congr 1
      rw [mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun s _ => by ring

#print axioms individual
#print axioms aggregate
end
end CappedRank
