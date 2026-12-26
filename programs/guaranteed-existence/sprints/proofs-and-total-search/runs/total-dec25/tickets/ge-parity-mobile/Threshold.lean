import Spectrum

/-! The number of exceptional row sets and the spectral contraction,
including the constant in the linear threshold. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
abbrev Rows (t D : ℕ) := {T : Finset (Fin t) // T.card ≤ 2*D}

theorem row_sets (t D : ℕ) :
    (Fintype.card (Rows t D) : ℝ) ≤ 32^(2*D)*(33/32)^t := by
  let s : Finset (Finset (Fin t)) := univ.filter fun T => T.card ≤ 2*D
  have card : Fintype.card (Rows t D) = s.card := Fintype.card_subtype _
  have one (T : Finset (Fin t)) (h : T ∈ s) : (1:ℝ) ≤ 32^(2*D) * (1/32)^T.card := by
    rw [one_div,inv_pow,← div_eq_mul_inv,le_div_iff₀ (by positivity),one_mul]
    exact pow_le_pow_right₀ (by norm_num) (mem_filter.mp h).2
  have le := sum_le_sum one
  rw [sum_const,nsmul_eq_mul,mul_one,← mul_sum] at le
  rw [card]
  refine le.trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  have all := prod_one_add (f := fun _ : Fin t => (1/32:ℝ)) univ
  simp only [prod_const,card_univ,Fintype.card_fin] at all
  rw [show (33/32:ℝ) = 1+1/32 by norm_num,all]
  exact sum_le_sum_of_subset_of_nonneg (fun T _ => mem_powerset.mpr (subset_univ _))
    (fun _ _ _ => by positivity)

def base (t D k : ℕ) : ℝ := 2^k * (25 * (2^k * (3/4)^(t-3*D)))

theorem decay {t D k : ℕ} (pos : 1 ≤ D) (le : k ≤ D) (large : 64*D ≤ t) :
    (Fintype.card (Rows t D) : ℝ) * base t D k < (1/32:ℝ)^D := by
  let n := t-64*D
  have eq : t = 64*D+n := by unfold n; omega
  have sub : t-3*D = 61*D+n := by omega
  refine lt_of_le_of_lt (mul_le_mul_of_nonneg_right (row_sets t D)
    (show 0 ≤ base t D k by unfold base; positivity)) ?_
  unfold base
  rw [sub,eq]
  have a : (2:ℝ)^k ≤ 2^D := pow_le_pow_right₀ (by norm_num) le
  have b : (25:ℝ) ≤ 25^D := by
    simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 25) pos
  calc
    _ ≤ (32:ℝ)^(2*D)*(33/32)^(64*D+n)*(2^D*(25^D*(2^D*(3/4)^(61*D+n)))) := by gcongr
    _ = ((32:ℝ)^2*(33/32)^64*(2*(25*(2*(3/4)^61))))^D * ((33/32)*(3/4))^n := by
      simp only [pow_add,pow_mul,mul_pow]
      ring
    _ ≤ ((32:ℝ)^2*(33/32)^64*(2*(25*(2*(3/4)^61))))^D :=
      mul_le_of_le_one_right (by positivity) (pow_le_one₀ (by norm_num) (by norm_num))
    _ < _ := pow_lt_pow_left₀ (by norm_num) (by positivity) (by omega)

theorem contract {t D k : ℕ} (pos : 1 ≤ D) (le : k ≤ D) (large : 64*D ≤ t) :
    (k : ℝ) * Fintype.card (Rows t D) * (∑ i ∈ range k, base t D k ^ (i+1)) < 1 := by
  let R : ℝ := Fintype.card (Rows t D)
  have hr : 1 ≤ R := by
    letI : Nonempty (Rows t D) := ⟨∅,by simp⟩
    unfold R
    exact_mod_cast Fintype.card_pos
  have hb : 0 ≤ base t D k := by unfold base; positivity
  have small : R * base t D k < (1/32:ℝ)^D := decay pos le large
  have low : base t D k ≤ 1 := by
    have h : (1/32:ℝ)^D ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    nlinarith
  have bounded : (∑ i ∈ range k, base t D k ^ (i+1)) ≤ k * base t D k := by
    have h := sum_le_card_nsmul (range k) (fun i => base t D k ^ (i+1))
      (base t D k) (fun i _ => by
        simpa only [pow_one] using pow_le_pow_of_le_one hb low (show 1 ≤ i+1 by omega))
    simpa only [card_range,nsmul_eq_mul] using h
  have kk : (k:ℝ) ≤ 2^D := by exact_mod_cast le.trans (Nat.lt_two_pow_self.le)
  refine lt_of_le_of_lt (mul_le_mul_of_nonneg_left bounded (by positivity)) ?_
  calc
    _ = (k:ℝ)^2 * (R * base t D k) := by unfold R; ring
    _ ≤ ((2:ℝ)^D)^2 * (1/32)^D :=
      mul_le_mul (pow_le_pow_left₀ (by positivity) kk _) small.le
        (mul_nonneg (by linarith) hb) (by positivity)
    _ = ((2:ℝ)^2*(1/32))^D := by rw [mul_pow,← pow_mul,← pow_mul,Nat.mul_comm D]
    _ < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)

/-- Spectral obstruction with explicit geometric hypotheses. The projection
space for each map can be indexed by a different observation function. -/
theorem obstruction {V X I A : Type} [AddCommGroup V] [Module K V] [Finite V]
    [Fintype X] [Fintype I] [Fintype A] {t D k : ℕ} {c : ℝ}
    {u : I → X → ℝ} (iso : Isometry u c) (hc : 0 < c)
    (Y : X → Set V) (f : X → ℝ) (C : I → Submodule K V) (nz : ∃ x, f x ≠ 0)
    (size : finrank K V ≤ k) (supp : ∀ x, f x ≠ 0 → (Y x).Nonempty)
    (orth : ∀ i, cf (u i) f ≠ 0 →
      (∑ x, if (Y x ∩ C i).Nonempty then u i x * f x else 0) = 0)
    (τ : ∀ d, Maps V (d+1) → Rows t D → X → A)
    (cover : ∀ d < k, ∀ p i, cf (u i) f ≠ 0 → C i ≤ LinearMap.ker p →
      ∃ r, Reads (τ d p r) (u i))
    (count : ∀ d < k, ∀ p r, rare Y p (τ d p r)
      ((2^k*(3/4:ℝ)^(t-3*D))^(d+1)))
    (pos : 1 ≤ D) (le : k ≤ D) : t < 64*D := by
  by_contra! large
  have bound := spectrum iso hc.le (b := 2^k*(3/4:ℝ)^(t-3*D))
    (by positivity) Y f C size supp orth τ cover count
  have mass : (0:ℝ) < ∑ i, cf (u i) f ^ 2 := by
    obtain ⟨x,hx⟩ := nz
    rw [iso]
    exact mul_pos hc (lt_of_lt_of_le (sq_pos_of_ne_zero hx)
      (single_le_sum (s := univ) (f := fun z => f z ^ 2) (fun _ _ => sq_nonneg _) (mem_univ x)))
  exact not_le_of_gt (mul_lt_of_lt_one_left mass (contract pos le large)) bound

#print axioms Mobile.obstruction
#print axioms Mobile.row_sets
#print axioms Mobile.contract
end
end Mobile
