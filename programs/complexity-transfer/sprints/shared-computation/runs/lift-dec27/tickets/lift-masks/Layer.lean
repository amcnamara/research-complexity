import Weighted
import Mode

/-! Exact uniform layer. Restrict only the Bob side before applying the
weighted inequality, to allow the stronger layer-only conclusion. -/
namespace Masks
open Finset
open scoped Classical
noncomputable section
variable {q : ℚ} {n t k : ℕ}

def count (y : Col n) := ∑ i, (if (y i).1 then 1 else 0 : ℕ)
def layer (t : ℕ) (B : Set (Col n)) : Set (Col n) := {y | y ∈ B ∧ count y = t}

def uniformB (_ : Table) : ℚ := 1/2

/-- Uniform rows, uniform orientation bits, and one of n choose t masks. -/
def mu (t : ℕ) (A : Set (Row n)) (B : Set (Col n)) : ℚ :=
  mass fair A * mass uniformB (layer t B) / n.choose t

lemma countLe (y : Col n) : count y ≤ n := by
  apply le_trans (b := ∑ _i : Fin n, (1:ℕ))
  · apply sum_le_sum
    intro i _
    split <;> omega
  · simp

lemma factor (q : ℚ) (y : Col n) :
    (∏ i, tilted q (y i)) =
      q^count y * (1-q)^(n-count y) * s q^count y * ∏ i, uniformB (y i) := by
  induction n with
  | zero => simp [count]
  | succ n ih =>
    obtain ⟨i,w,rfl⟩ : ∃ (i : Table) (w : Col n), y = pre i w :=
      ⟨_,_,(Fin.cons_self_tail y).symm⟩
    have cnt : count (pre i w) = (if i.1 then 1 else 0) + count w := by
      simp only [count,Fin.sum_univ_succ,pre0,preS]
    rw [Fin.prod_univ_succ,Fin.prod_univ_succ,cnt]
    simp only [pre0,preS,ih w]
    have cle := countLe w
    cases ie : i.1
    · simp only [tilted,ie,Bool.false_eq_true,if_false, zero_add,
        show n+1-count w = (n-count w)+1 by omega, pow_succ,uniformB]
      ring
    · simp only [tilted,ie,if_true,show n+1-(1+count w) = n-count w by omega,
        pow_add,pow_one,uniformB]
      ring

lemma layerFactor (q : ℚ) (t : ℕ) (B : Set (Col n)) :
    mass (tilted q) (layer t B) =
    q^t * (1-q)^(n-t) * s q^t * mass uniformB (layer t B) := by
  unfold mass
  rw [mul_sum]
  apply sum_congr rfl
  intro y _
  by_cases hy : y ∈ layer t B
  · rw [if_pos hy,if_pos hy,factor,hy.2]
  · rw [if_neg hy,if_neg hy,mul_zero]

theorem exactLayer (lo : 0 < q) (hi : q < 1) (h : (n:ℚ)*q = (t:ℚ)) (ht : t ≤ n)
    {A : Set (Row n)} {B : Set (Col n)}
    (gap : ∀ C, Contains A (layer t B) C → k ≤ pins C) :
    mu t A B * s q^t ≤ ((n:ℚ)+1) * s q^k := by
  have b := forbidden lo hi gap
  rw [layerFactor q t] at b
  have hc : (n.choose t : ℚ) ≠ 0 := by exact_mod_cast (Nat.choose_pos ht).ne'
  have nn : 0 ≤ mu t A B * s q^t :=
    mul_nonneg (div_nonneg (mul_nonneg (mass0 fair0 A)
      (mass0 (by intro i; norm_num [uniformB]) _)) (Nat.cast_nonneg _))
      (pow_nonneg (sPos lo hi).le _)
  have step : bin q n t * (mu t A B * s q^t) ≤ s q^k := by
    unfold bin mu
    rw [mul_assoc _ (n.choose t : ℚ),← mul_assoc (n.choose t : ℚ),mul_div_cancel₀ _ hc]
    linarith only [b]
  calc
    _ ≤ ((n:ℚ)+1) * bin q n t * (mu t A B * s q^t) :=
      le_mul_of_one_le_left nn (mode lo hi h ht)
    _ ≤ _ := by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left step (by positivity)

/-- Strict direction. The rectangle has a witness cube wholly on the layer. -/
theorem largeRectangle (lo : 0 < q) (hi : q < 1) (h : (n:ℚ)*q = (t:ℚ)) (ht : t ≤ n)
    {A : Set (Row n)} {B : Set (Col n)}
    (big : ((n:ℚ)+1) * s q^k < mu t A B * s q^t) :
    ∃ C, Contains A (layer t B) C ∧ pins C < k := by
  by_contra! fail
  exact (not_le_of_gt big) (exactLayer lo hi h ht fail)

#print axioms largeRectangle
end
end Masks
