import Mathlib.Analysis.InnerProductSpace.Projection
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset
open scoped RealInnerProductSpace

/-! Adversarial deletion after sampling. Index positions may have repeated vectors. -/
namespace Available
variable {E I : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [Fintype I] [DecidableEq I]

/-- The exceptional set may depend on the entire list. -/
theorem survive (w : I → E) (bad : Finset I)
    (few : 64 * bad.card ≤ Fintype.card I)
    (many : ∀ y : E, Fintype.card I ≤
      32 * (univ.filter fun i => ‖y‖ ≤ 4 * |⟪w i, y⟫|).card) (y : E) :
    (Fintype.card I : ℝ) * ‖y‖^2 ≤ 1024 * ∑ i ∈ univ \ bad, ⟪w i, y⟫^2 := by
  let T := univ.filter fun i => ‖y‖ ≤ 4 * |⟪w i, y⟫|
  have large : Fintype.card I ≤ 32 * T.card := many y
  have cnt : Fintype.card I ≤ 64 * (T \ bad).card := by
    have h := le_card_sdiff bad T
    omega
  have realcnt : (Fintype.card I : ℝ) ≤ 64 * ((T \ bad).card : ℝ) := by exact_mod_cast cnt
  have sub : T \ bad ⊆ univ \ bad := fun i hi =>
    mem_sdiff.mpr ⟨mem_univ i, (mem_sdiff.mp hi).2⟩
  calc
    _ ≤ (64 * ((T \ bad).card : ℝ)) * ‖y‖^2 :=
      mul_le_mul_of_nonneg_right realcnt (sq_nonneg _)
    _ = ∑ _i ∈ T \ bad, 64 * ‖y‖^2 := by rw [sum_const, nsmul_eq_mul]; ring
    _ ≤ ∑ i ∈ T \ bad, 1024 * ⟪w i, y⟫^2 := by
      refine sum_le_sum fun i hi => ?_
      have h : ‖y‖ ≤ 4 * |⟪w i, y⟫| := (mem_filter.mp (mem_sdiff.mp hi).1).2
      have h2 := pow_le_pow_left₀ (norm_nonneg _) h 2
      rw [mul_pow, sq_abs] at h2
      linarith
    _ ≤ ∑ i ∈ univ \ bad, 1024 * ⟪w i, y⟫^2 :=
      sum_le_sum_of_subset_of_nonneg sub fun i _ _ => by positivity
    _ = _ := by rw [mul_sum]

variable [FiniteDimensional ℝ E] [Nonempty I]

/-- w are the raw sign vectors, b the actual mixed moments.
    The common distortion D need not commute with the empirical Gram matrix. -/
theorem synthesize (w b : I → E) (D : E →ₗ[ℝ] E) (bad : Finset I)
    (few : 64 * bad.card ≤ Fintype.card I)
    (many : ∀ y : E, Fintype.card I ≤
      32 * (univ.filter fun i => ‖y‖ ≤ 4 * |⟪w i, y⟫|).card)
    (moment : ∀ i x, ⟪b i, x⟫ = ⟪w i, D x⟫)
    {R m : ℝ} (hr : 0 ≤ R) (hm : 0 ≤ m)
    (scale : ∀ x, ‖x‖ ≤ R * ‖D x‖) (length : ∀ i, ‖w i‖ ≤ m) :
    ∃ v : I → E, (∀ x : E, ∑ i ∈ univ \ bad, ⟪b i, x⟫ • v i = (1/4 : ℝ) • x) ∧
      ∑ i ∈ univ \ bad, ‖v i‖ ≤ 256 * R * m := by
  let N := (Fintype.card I : ℝ)
  have hn : 0 < N := by unfold N; positivity
  let S := univ \ bad
  let A : E →ₗ[ℝ] E := ∑ i ∈ S, (innerₗ E (b i)).smulRight (w i)
  have act (x : E) : A x = ∑ i ∈ S, ⟪b i, x⟫ • w i := by
    unfold A
    rw [LinearMap.sum_apply]
    exact sum_congr rfl fun _ _ => rfl
  have bound (x : E) : N * ‖x‖ ≤ 1024 * R * ‖A x‖ := by
    have lower : N * ‖D x‖ ≤ 1024 * ‖A x‖ := by
      rcases (norm_nonneg (D x)).eq_or_lt with hz | hp
      · rw [← hz, mul_zero]; positivity
      apply le_of_mul_le_mul_right _ hp
      have dot : ⟪A x, D x⟫ = ∑ i ∈ S, ⟪w i, D x⟫^2 := by
        rw [act, sum_inner]
        exact sum_congr rfl fun i _ => by rw [real_inner_smul_left, moment, sq]
      calc
        _ = N * ‖D x‖^2 := by ring
        _ ≤ 1024 * ⟪A x, D x⟫ := by rw [dot]; exact survive w bad few many (D x)
        _ ≤ _ := by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (real_inner_le_norm _ _) (by norm_num)
    calc
      _ ≤ N * (R * ‖D x‖) := mul_le_mul_of_nonneg_left (scale x) hn.le
      _ = R * (N * ‖D x‖) := by ring
      _ ≤ R * (1024 * ‖A x‖) := mul_le_mul_of_nonneg_left lower hr
      _ = _ := by ring
  have inj : Function.Injective A := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    have h := bound x
    rw [hx, norm_zero, mul_zero] at h
    exact norm_le_zero_iff.mp (nonpos_of_mul_nonpos_right h hn)
  let e := LinearEquiv.ofInjectiveEndo A inj
  have inv (x : E) : e.symm (A x) = x := e.symm_apply_apply x
  refine ⟨fun i => (1/4 : ℝ) • e.symm (w i), ?_, ?_⟩
  · intro x
    have eq := inv x
    rw [act, map_sum] at eq
    simp only [map_smul] at eq
    calc
      _ = (1/4 : ℝ) • ∑ i ∈ S, ⟪b i, x⟫ • e.symm (w i) := by
        rw [Finset.smul_sum]
        exact sum_congr rfl fun _ _ => smul_comm _ _ _
      _ = _ := by rw [eq]
  · apply le_of_mul_le_mul_left _ hn
    rw [mul_sum]
    calc
      _ ≤ ∑ _i ∈ S, 256 * R * m := by
        refine sum_le_sum fun i _ => ?_
        have h := bound (e.symm (w i))
        have hh : A (e.symm (w i)) = w i := e.apply_symm_apply _
        rw [hh] at h
        rw [norm_smul, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 1/4)]
        linarith [mul_le_mul_of_nonneg_left (length i) (by positivity : 0 ≤ 1024 * R)]
      _ ≤ _ := by
        rw [sum_const, nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_univ S)) (by positivity)

#print axioms survive
#print axioms synthesize
end Available
