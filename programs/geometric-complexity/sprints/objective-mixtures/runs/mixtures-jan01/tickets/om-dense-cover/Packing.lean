import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Packing

/-- A unit of decreasing mass pays at most one largest prefix, even with negative drops. -/
theorem prefix_bound (z d : ℕ → ℝ) (D : ℝ) (n : ℕ)
    (start : z 0 ≤ 1) (last : 0 ≤ z n)
    (decr : ∀ i, i < n → z (i+1) ≤ z i)
    (cap : ∀ i, i ≤ n → ∑ j ∈ Finset.range i, d j ≤ D) :
    ∑ j ∈ Finset.range n, z j * d j ≤ D := by
  have aux (m : ℕ) (hm : m ≤ n) :
      ∑ j ∈ Finset.range m, z j * d j +
        z m * (D - ∑ j ∈ Finset.range m, d j) ≤ D := by
    induction m with
    | zero =>
      have hd := cap 0 (Nat.zero_le n)
      simp only [Finset.range_zero, Finset.sum_empty] at hd ⊢
      linarith [mul_le_mul_of_nonneg_right start hd]
    | succ m ih =>
      have h := ih (Nat.le_of_succ_le hm)
      have r := mul_le_mul_of_nonneg_right (decr m hm) (sub_nonneg.mpr (cap (m+1) hm))
      rw [Finset.sum_range_succ] at r
      rw [Finset.sum_range_succ, Finset.sum_range_succ]
      linarith
  linarith [aux n (le_refl n), mul_nonneg last (sub_nonneg.mpr (cap n (le_refl n)))]

theorem normalization (M D a b : ℝ)
    (h : -2*M-D ≤ a+b) (ha : a ≤ M-D) (hb : b ≤ M) :
    -3*M ≤ b ∧ D ≤ M-a ∧ M-a ≤ D + 4*M := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem mono (M D a r L : ℝ) (hd : 0 < D) (low : D ≤ M-a)
    (high : M-a ≤ D+4*M) (path : |r-a| ≤ L) :
    |(M-r)/D-1| ≤ (4*M+L)/D := by
  rw [div_sub_one hd.ne', abs_div, abs_of_pos hd]
  apply div_le_div_of_nonneg_right _ hd.le
  rw [abs_le] at path ⊢
  constructor <;> linarith

theorem error (M D : ℝ) (hm : 0 < M) (hd : 98303*M ≤ D) :
    (4*M+12*(5*M))/D < 1/1024 := by
  rw [div_lt_iff₀ (by linarith : 0 < D)]
  linarith

/-- One preimage suffices for all summands when there is no support deficit. -/
theorem together {I : Type} (s : Finset I) (h q : I → ℝ)
    (le : ∀ i ∈ s, q i ≤ h i) (tight : ∑ i ∈ s, q i = ∑ i ∈ s, h i)
    (j : I) (hj : j ∈ s) : q j = h j := by
  apply le_antisymm (le j hj)
  by_contra! fail
  exact (Finset.sum_lt_sum le ⟨j, hj, fail⟩).ne tight

/-- Equal squared norms and the midpoint condition force equal digits. -/
theorem sphere {I : Type} (s : Finset I) (x y z : I → ℝ)
    (hx : ∑ i ∈ s, (x i)^2 = ∑ i ∈ s, (z i)^2)
    (hy : ∑ i ∈ s, (y i)^2 = ∑ i ∈ s, (z i)^2)
    (mid : ∀ i, x i + y i = 2*z i)
    (j : I) (hj : j ∈ s) : x j = y j := by
  have ident (i : I) :
      (x i-y i)^2 = 2*(x i)^2 + 2*(y i)^2 - 4*(z i)^2 := by
    nlinarith [congrArg (fun a : ℝ => a^2) (mid i)]
  have total : ∑ i ∈ s, (x i-y i)^2 = 0 := by
    simp_rw [ident]
    rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
        ← Finset.mul_sum, ← Finset.mul_sum, hx, hy]
    ring
  have one := (Finset.sum_eq_zero_iff_of_nonneg
    (s := s) (f := fun i => (x i-y i)^2) (fun i _ => sq_nonneg _)).mp total j hj
  nlinarith

theorem triangle (x y z a b c : ℤ)
    (ab : y-x = a) (bc : z-y = b) (ac : z-x = 2*c)
    (free : a+b = 2*c → a = b) : a = b ∧ b = c := by
  have h := free (by linarith)
  exact ⟨h, by linarith⟩

theorem marks (k u B T : ℝ) (hu : 0 < u)
    (cost : B/2 ≤ T * (2*k/u)^2) : B*u^2 ≤ 8*T*k^2 := by
  rw [div_pow, ← mul_div_assoc, le_div_iff₀ (pow_pos hu 2 : 0 < u^2)] at cost
  linarith

#print axioms prefix_bound
#print axioms normalization
#print axioms mono
#print axioms error
#print axioms together
#print axioms sphere
#print axioms triangle
#print axioms marks

end DenseCover.Packing
