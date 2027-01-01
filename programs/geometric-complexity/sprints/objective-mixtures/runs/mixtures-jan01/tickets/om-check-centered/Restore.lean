import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Scalar correction in the centered chart. Steps are numbered from zero.
R is the residual in the comparison coordinates. The coefficient sum B
and the omitted minimum y are kept separate. -/
namespace CenteredReview
open Finset

variable {I : Type*}

/-- Both missing-coordinate and vector expansions use the very same
nonnegative coefficients. No division by an earlier scale is needed. -/
theorem unroll (n : ℕ) (B y : ℝ) (p q a : ℕ → ℝ) (σ : ℕ → ℤ)
    (R v : ℕ → I → ℝ)
    (start : p 0 = B * y)
    (step : ∀ i < n, p (i+1) = q i * p i - a i * σ i)
    (digits : ∀ i < n, ∀ e, R (i+1) e = q i * R i e - a i * v i e)
    (pos : ∀ i < n, 0 < q i ∧ 0 ≤ a i) :
    ∃ P : ℝ, 0 < P ∧ ∃ L : ℕ → ℝ, (∀ i, 0 ≤ L i) ∧
      P * (B * y) = p n + ∑ i ∈ range n, L i * σ i ∧
      ∀ e, P * R 0 e = R n e + ∑ i ∈ range n, L i * v i e := by
  induction n with
  | zero =>
    refine ⟨1,one_pos,fun _ => 0,fun _ => le_rfl,?_,?_⟩ <;> simp [start]
  | succ n ih =>
    obtain ⟨P,hP,L,hL,sp,sr⟩ := ih (fun i hi => step i (by omega))
      (fun i hi => digits i (by omega)) (fun i hi => pos i (by omega))
    obtain ⟨hq,ha⟩ := pos n (by omega)
    let L' (i : ℕ) := if i = n then a n else q n * L i
    have update (x : ℕ → ℝ) :
        ∑ i ∈ range (n+1), L' i * x i =
          q n * (∑ i ∈ range n, L i * x i) + a n * x n := by
      rw [sum_range_succ, mul_sum]
      have h : L' n = a n := if_pos rfl
      rw [h]
      congr 1
      refine sum_congr rfl fun i hi => ?_
      rw [show L' i = q n * L i from if_neg (mem_range.mp hi).ne, mul_assoc]
    refine ⟨q n * P, mul_pos hq hP, L', ?_, ?_, ?_⟩
    · intro i
      unfold L'
      split
      · exact ha
      · exact mul_nonneg hq.le (hL i)
    · rw [mul_assoc, sp, step n (by omega), update (fun i => (σ i : ℝ))]
      ring
    · intro e
      rw [mul_assoc, sr e, digits n (by omega) e, update (fun i => v i e)]
      ring

/-- A true vertex at a live, clean prefix supplies a positive multiple
of the original row. The finite cap comparison is a separate hypothesis. -/
theorem restore (n : ℕ) (B y C : ℝ) (p q a : ℕ → ℝ) (σ : ℕ → ℤ)
    (R v : ℕ → I → ℝ) (hB : 0 < B) (hC : 0 < C)
    (start : p 0 = B * y)
    (step : ∀ i < n, p (i+1) = q i * p i - a i * σ i)
    (digits : ∀ i ≤ n, ∀ e, R (i+1) e = q i * R i e - a i * v i e)
    (pos : ∀ i ≤ n, 0 < q i ∧ 0 < a i)
    (bound : ∀ e, |R (n+1) e| ≤ a (n+1)) (con : C * a (n+1) ≤ a n) :
    ∃ P : ℝ, 0 < P ∧ ∃ L : ℕ → ℝ, (∀ i, 0 ≤ L i) ∧
      a (n+1) / a n ≤ 1/C ∧ (∀ e, |R (n+1) e / a n| ≤ a (n+1)/a n) ∧
      (q n * p n / a n + ∑ i ∈ range n, L i * σ i) / B = P * y ∧
      ∀ e, v n e + (∑ i ∈ range n, L i * v i e) + R (n+1) e / a n = P * R 0 e := by
  obtain ⟨P,hP,L,hL,sp,sr⟩ := unroll n B y p q a σ R v start step
    (fun i hi => digits i hi.le) (fun i hi => ⟨(pos i hi.le).1,(pos i hi.le).2.le⟩)
  obtain ⟨hq,ha⟩ := pos n le_rfl
  let c := q n / a n
  have hc : 0 < c := div_pos hq ha
  refine ⟨c*P, mul_pos hc hP, fun i => c * L i, fun i => mul_nonneg hc.le (hL i),
    ?_, ?_, ?_, ?_⟩
  · rw [div_le_div_iff₀ ha hC]
    linarith
  · intro e
    rw [abs_div, abs_of_pos ha]
    exact div_le_div_of_nonneg_right (bound e) ha.le
  · simp_rw [mul_assoc c (L _), ← mul_sum]
    rw [div_eq_iff hB.ne', show q n * p n / a n = c * p n by unfold c; ring,
        ← mul_add, ← sp]
    ring
  · intro e
    simp_rw [mul_assoc c (L _), ← mul_sum]
    rw [digits n le_rfl e, mul_assoc c P, sr]
    unfold c
    field_simp
    ring

/-- A successful cap at this size supplies a reading for this word.
Before ties are used, keep the entire prefix correction in the sign. -/
def Reading (σ t : ℕ → ℤ) (i : ℕ) (η : ℝ) :=
  ∃ (θ err cost : ℝ) (L : ℕ → ℝ),
    0 ≤ θ - (t i:ℝ) + err + ∑ j ∈ range i, L j * ((σ j:ℝ) - t j) ∧
    err ≤ cost ∧ θ + cost ≤ (σ i:ℝ) + 1 - η

lemma bounds (σ t : ℕ → ℤ) (i : ℕ) (η : ℝ) (Q : ℤ)
    (positive : 0 < η) (tight : ∀ j < i, σ j = t j)
    (high : t i ≤ Q-1) (cert : σ i < Q-1 → Reading σ t i η) :
    t i ≤ σ i := by
  by_contra! bad
  obtain ⟨θ,err,cost,L,h,he,hc⟩ := cert (by omega)
  have cancel : ∑ j ∈ range i, L j * ((σ j:ℝ) - t j) = 0 := by
    exact sum_eq_zero fun j hj => by rw [tight j (mem_range.mp hj),sub_self,mul_zero]
  have gap : (σ i:ℝ)+1 ≤ t i := by exact_mod_cast (show σ i+1 ≤ t i by omega)
  linarith

/-- Backwards induction on the corrected reading p+z, where z is the
word applied to the residual. The upper inequality is used only if no
low extreme has occurred. Strict digits discharge the rest of the tail. -/
theorem backward (N : ℕ) (H C η : ℝ) (Q : ℤ) (σ t : ℕ → ℤ)
    (p z a q r : ℕ → ℝ) (hc : 2*H < C) (hη : 0 < η)
    (aN : a N = 0) (zN : z N = 0) (pn : 0 ≤ p 0)
    (digit : ∀ i < N, -Q < t i ∧ t i ≤ Q-1)
    (cap : ∀ i < N, σ i < Q-1 → Reading σ t i η)
    (scale : ∀ i < N, 0 < q i ∧ 0 < a i ∧ 0 ≤ a (i+1) ∧ C*a (i+1) ≤ a i)
    (res : ∀ i < N, z (i+1) = q i*z i + a i*t i ∧ -H*a (i+1) ≤ z (i+1))
    (lower : ∀ i < N, -H*a (i+1) ≤ p (i+1))
    (upper : ∀ i < N, (∀ j ≤ i, -Q < σ j) →
      r i ≤ p i ∧ p (i+1) ≤ q i*r i - a i*σ i) :
    0 ≤ p 0 + z 0 := by
  let P (i : ℕ) := (∀ j < i, σ j = t j) → 0 ≤ p i + z i
  have last : P N := by
    intro _
    rw [zN, add_zero]
    cases N with
    | zero => exact pn
    | succ m =>
      have h := lower m (by omega)
      rwa [aN,mul_zero] at h
  have prev (i : ℕ) (hi : i < N) (_ : 0 ≤ i) (next : P (i+1)) : P i := by
    intro ties
    have ht := bounds σ t i η Q hη ties (digit i hi).2 (cap i hi)
    have notLow (j : ℕ) (hj : j ≤ i) : -Q < σ j := by
      rcases eq_or_lt_of_le hj with rfl|h
      · exact (digit j hi).1.trans_le ht
      rw [ties j h]
      exact (digit j (h.trans hi)).1
    obtain ⟨hr,hu⟩ := upper i hi notLow
    obtain ⟨hrz,hz⟩ := res i hi
    obtain ⟨hq,ha,han,hc'⟩ := scale i hi
    have walk : p (i+1) + z (i+1) + a i * ((σ i:ℝ) - t i) ≤
        q i * (p i + z i) := by
      linarith [mul_le_mul_of_nonneg_left hr hq.le]
    apply le_of_mul_le_mul_left _ hq
    rw [mul_zero]
    apply le_trans _ walk
    rcases eq_or_lt_of_le ht with eq|gt
    · have ok : ∀ j < i+1, σ j = t j := by
        intro j hj
        rcases eq_or_lt_of_le (Nat.le_of_lt_succ hj) with h|h
        · rw [h,eq]
        exact ties j h
      rw [eq, sub_self, mul_zero, add_zero]
      exact next ok
    · have gap : (1:ℝ) ≤ (σ i:ℝ) - t i := by
        exact le_sub_iff_add_le.mpr (by exact_mod_cast (show 1 + t i ≤ σ i by omega))
      have margin := (mul_le_mul_of_nonneg_right hc.le han).trans hc'
      linarith [lower i hi, mul_le_mul_of_nonneg_left gap ha.le]
  exact (Nat.decreasingInduction' (P := P) prev (Nat.zero_le N) last)
    (fun j hj => by omega)

#print axioms unroll
#print axioms restore
#print axioms bounds
#print axioms backward

end CenteredReview
