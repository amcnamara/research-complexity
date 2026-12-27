import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite dependence and averaging estimates for the replicated cube.
V indexes vertices, Ω the random choices and I the table indices. -/
namespace Cap
noncomputable section
open Finset Real

variable {V Ω I : Type*}

section Average
variable [Fintype Ω] (w : Ω → ℝ)

def avg (z : Ω → ℝ) := ∑ ω, w ω * z ω

lemma swap [Fintype I] (z : I → Ω → ℝ) :
    (∑ i, avg w (z i)) = avg w (fun ω => ∑ i, z i ω) := by
  simp only [avg, mul_sum]
  rw [sum_comm]

lemma compare (hw : ∀ ω, 0 ≤ w ω) {x y : Ω → ℝ} (h : ∀ ω, x ω ≤ y ω) :
    avg w x ≤ avg w y :=
  sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left (h ω) (hw ω)

lemma constant (hw : ∑ ω, w ω = 1) (a : ℝ) :
    avg w (fun _ => a) = a := by
  rw [avg, ← sum_mul, hw, one_mul]

end Average

section Hit
variable [DecidableEq V]

def hit (A : Finset V) (v : V) : ℝ := if v ∈ A then 1 else 0
def miss (A B : Finset V) : ℝ := if Disjoint A B then 1 else 0

lemma delete_one (A B : Finset V) (v : V) :
    miss A B ≤ miss A (B.erase v) := by
  by_cases hd : Disjoint A B
  · simp [miss, hd, disjoint_of_subset_right (erase_subset v B) hd]
  · simp only [miss, if_neg hd]
    split <;> norm_num

variable [Fintype V]

lemma hit_count (A : Finset V) : (∑ v, hit A v) = A.card := by
  simp only [hit, sum_boole]
  simp

/-- When the ball is hit, only its unique hit can contribute. -/
theorem one_hit (A B : Finset V) :
    (∑ v, hit A v * miss A (B.erase v)) ≤ A.card * miss A B + 1 := by
  by_cases hd : Disjoint A B
  · have h (v : V) : miss A (B.erase v) = 1 := by
      simp [miss, disjoint_of_subset_right (erase_subset v B) hd]
    simp only [h, mul_one, hit_count]
    simp [miss, hd]
  · obtain ⟨u,hu,hb⟩ := not_disjoint_iff.mp hd
    rw [sum_eq_single u]
    · simp only [miss, hit, if_neg hd, if_pos hu, mul_zero, zero_add, one_mul]
      split <;> norm_num
    · intro v _ hv
      have ne : ¬Disjoint A (B.erase v) :=
        not_disjoint_iff.mpr ⟨u,hu,mem_erase.mpr ⟨Ne.symm hv, hb⟩⟩
      simp [miss, ne]
    · exact fun h => (h (mem_univ _)).elim

variable [Fintype Ω] (w : Ω → ℝ)

/-- Independence of the choice at v from the miss after deleting v.
No independence is assumed between different table indices. -/
def Fresh (A : Ω → Finset V) (B : Finset V) :=
  ∀ v, avg w (fun ω => hit (A ω) v) * avg w (fun ω => miss (A ω) (B.erase v)) =
    avg w (fun ω => hit (A ω) v * miss (A ω) (B.erase v))

/-- The one-center estimate in (5), before dividing by vertex count. -/
theorem correction (hw : ∀ ω, 0 ≤ w ω) (mass : ∑ ω, w ω = 1)
    (A : Ω → Finset V) (B : Finset V) (fresh : Fresh w A B) :
    avg w (fun ω => ((A ω).card : ℝ)) * avg w (fun ω => miss (A ω) B) ≤
      avg w (fun ω => ((A ω).card : ℝ) * miss (A ω) B) + 1 := by
  have point (v : V) :
      avg w (fun ω => hit (A ω) v) * avg w (fun ω => miss (A ω) B) ≤
        avg w (fun ω => hit (A ω) v * miss (A ω) (B.erase v)) := by
    rw [← fresh v]
    have hn : 0 ≤ avg w (fun ω => hit (A ω) v) := by
      apply sum_nonneg
      intro ω _
      apply mul_nonneg (hw ω)
      simp only [hit]
      split <;> norm_num
    exact mul_le_mul_of_nonneg_left (compare w hw (fun ω => delete_one (A ω) B v)) hn
  have h := sum_le_sum (s := univ) fun v _ => point v
  rw [← sum_mul, swap, swap] at h
  simp only [hit_count] at h
  apply h.trans
  apply le_trans (compare w hw (fun ω => one_hit (A ω) B)) _
  simp only [avg, mul_add, sum_add_distrib, mul_one, mass, le_refl]

def missed (B : V → Finset V) (A : Finset V) := ∑ c, miss A (B c)

/-- Sum the correction over all centers, in unnormalized counts. -/
theorem centers (hw : ∀ ω, 0 ≤ w ω) (mass : ∑ ω, w ω = 1)
    (A : Ω → Finset V) (B : V → Finset V) (fresh : ∀ c, Fresh w A (B c))
    (L : ℝ) (far : ∀ ω, ((A ω).card : ℝ) * missed B (A ω) ≤ L) :
    avg w (fun ω => ((A ω).card : ℝ)) * avg w (fun ω => missed B (A ω)) ≤
      L + Fintype.card V := by
  have h := sum_le_sum (s := univ) fun c _ => correction w hw mass A (B c) (fresh c)
  rw [← mul_sum, sum_add_distrib, swap, swap, sum_const, card_univ, nsmul_eq_mul, mul_one] at h
  simp only [← mul_sum] at h
  apply h.trans
  exact add_le_add_right ((compare w hw far).trans (constant w mass L).le) _

end Hit

/-- A small density times miss probability bounds the price of each index. -/
theorem log_cost {p f m : ℝ} (hf : 0 < f) (hf1 : f ≤ 1) (hp : 0 ≤ p) (hp1 : p ≤ 1)
    (small : f*p ≤ exp (1-m)) : m*p ≤ 1 - log f := by
  have sign := Real.log_nonpos hf.le hf1
  rcases hp.eq_or_lt with h | h
  · rw [← h, mul_zero]
    linarith
  · have a := Real.log_le_log (mul_pos hf h) small
    rw [Real.log_mul hf.ne' h.ne', Real.log_exp] at a
    have b := Real.log_le_sub_one_of_pos (inv_pos.mpr h)
    rw [Real.log_inv] at b
    have u := mul_le_mul_of_nonneg_left b hp
    rw [mul_sub, mul_inv_cancel₀ h.ne'] at u
    linarith only [mul_le_mul_of_nonneg_left a hp, u,
      mul_nonneg (sub_nonneg.mpr hp1) (neg_nonneg.mpr sign)]

section Report
variable [Fintype Ω] [Fintype V] [DecidableEq V] (w : Ω → ℝ)

/-- In the application L = n² exp(-m). Balanced groups give the lower bound
on expected support size. The inequality is multiplied by the vertex count. -/
theorem one_index (hw : ∀ ω, 0 ≤ w ω) (mass : ∑ ω, w ω = 1)
    (A : Ω → Finset V) (B : V → Finset V) (fresh : ∀ c, Fresh w A (B c))
    (f m n L : ℝ) (hn : 0 < n) (size : (Fintype.card V : ℝ) = n)
    (hf : 0 < f) (hf1 : f ≤ 1) (balance : n*f ≤ 2 * avg w (fun ω => ((A ω).card : ℝ)))
    (far : ∀ ω, ((A ω).card : ℝ)*missed B (A ω) ≤ L)
    (scale : 2*(L+n) ≤ n^2 * exp (1-m)) :
    m * avg w (fun ω => missed B (A ω)) ≤ n * (1-log f) := by
  let a := avg w (fun ω => missed B (A ω))
  have ha : 0 ≤ a := by
    apply sum_nonneg
    intro ω _
    apply mul_nonneg (hw ω)
    apply sum_nonneg
    intro c _
    unfold miss
    split <;> norm_num
  have hi : a ≤ n := by
    have upper (ω : Ω) : missed B (A ω) ≤ n := by
      calc
        _ ≤ ∑ _c : V, (1 : ℝ) := by
          apply sum_le_sum
          intro c _
          unfold miss
          split <;> norm_num
        _ = n := by simp [size]
    exact (compare w hw upper).trans (constant w mass n).le
  have h := centers w hw mass A B fresh L far
  rw [size] at h
  have point : f * (a/n) ≤ exp (1-m) := by
    rw [← mul_div_assoc, div_le_iff₀ hn]
    apply le_of_mul_le_mul_left _ hn
    change avg w (fun ω => ((A ω).card : ℝ)) * a ≤ L+n at h
    linarith only [scale, h, mul_le_mul_of_nonneg_right balance ha]
  have pay := log_cost hf hf1 (div_nonneg ha hn.le) ((div_le_one hn).mpr hi) point
  rw [← mul_div_assoc, div_le_iff₀ hn, mul_comm _ n] at pay
  exact pay

variable [Fintype I]

/-- For each representative choice and center, at most q indices can be hit.
Equivalently at least card I - q indices are missed. -/
theorem report (hw : ∀ ω, 0 ≤ w ω) (mass : ∑ ω, w ω = 1)
    (A : I → Ω → Finset V) (B : V → Finset V) (f : I → ℝ)
    (m n L q : ℝ) (hm : 0 < m) (hn : 0 < n) (size : (Fintype.card V : ℝ) = n)
    (scale : 2*(L+n) ≤ n^2 * exp (1-m))
    (fresh : ∀ i c, Fresh w (A i) (B c))
    (balance : ∀ i, n*f i ≤ 2 * avg w (fun ω => ((A i ω).card : ℝ)))
    (far : ∀ i ω, ((A i ω).card : ℝ)*missed B (A i ω) ≤ L)
    (hf : ∀ i, 0 < f i) (hf1 : ∀ i, f i ≤ 1)
    (count : (∑ i, -log (f i)) ≤ Fintype.card I * (1+log 2))
    (cap : ∀ ω c, (Fintype.card I : ℝ) - q ≤ ∑ i, miss (A i ω) (B c)) :
    Fintype.card I * (1-(2+log 2)/m) ≤ q := by
  have upper := sum_le_sum (s := univ) fun i _ =>
    one_index w hw mass (A i) B (fresh i) (f i) m n L hn size (hf i) (hf1 i)
      (balance i) (far i) scale
  rw [← mul_sum, ← mul_sum, swap, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul,
    mul_one] at upper
  have lower (ω : Ω) : n * (Fintype.card I - q) ≤ ∑ i, missed B (A i ω) := by
    have h := sum_le_sum (s := univ) fun c _ => cap ω c
    rw [sum_const, card_univ, nsmul_eq_mul, size, sum_comm] at h
    exact h
  have havg := compare w hw lower
  rw [constant w mass] at havg
  rw [sum_neg_distrib] at count
  have small : m * (Fintype.card I - q) ≤ Fintype.card I * (2 + log 2) := by
    apply le_of_mul_le_mul_left _ hn
    linarith only [mul_le_mul_of_nonneg_left havg hm.le, upper,
      mul_le_mul_of_nonneg_left count hn.le]
  rw [mul_sub, ← mul_div_assoc, sub_le_comm, le_div_iff₀ hm]
  linarith only [small]

end Report

#print axioms one_hit
#print axioms correction
#print axioms centers
#print axioms log_cost
#print axioms one_index
#print axioms report
end
end Cap
