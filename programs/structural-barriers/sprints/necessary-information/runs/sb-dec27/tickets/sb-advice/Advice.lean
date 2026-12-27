import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! An exponential moment for a row with a joint hint, then a bound
    on the size of a dictionary indexed by an arbitrary supplier message.
    All finite sums are unnormalized. -/
namespace RowAdvice

open Finset Real

variable {I A U Z M : Type*}

-- The half-argument inequality of sb-chain/Bias.lean, in factored form.
private theorem scalar (s a : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) :
    exp (s * a) ≤ 2 * (1 + exp s * a ^ 2) := by
  have h := convexOn_exp.2 (Set.mem_univ (0 : ℝ)) (Set.mem_univ (s / 2))
    (sub_nonneg.mpr hb) ha (by ring : 1 - a + a = 1)
  simp only [smul_eq_mul, mul_zero, zero_add, exp_zero, mul_one] at h
  have h' : exp (a * (s / 2)) ≤ 1 + a * exp (s / 2) := by linarith
  have hs := pow_le_pow_left₀ (exp_pos _).le h' 2
  have he : exp (s * a) = exp (a * (s / 2)) ^ 2 := by
    rw [sq, ← exp_add]; congr 1; ring
  have hf : exp s = exp (s / 2) ^ 2 := by
    rw [sq, ← exp_add]; congr 1; ring
  rw [he, hf]
  nlinarith only [hs, sq_nonneg (1 - a * exp (s / 2))]

private theorem expSum {ι : Type*} (T : Finset ι) (f : ι → ℝ) :
    exp (∑ i ∈ T, f i) = ∏ i ∈ T, exp (f i) := by
  classical
  induction T using Finset.induction_on with
  | empty => simp
  | @insert j T hj ih => rw [sum_insert hj, prod_insert hj, exp_add, ih]

private theorem high (L B h : ℝ) (l : 1 ≤ L) (b : 1 ≤ B) (hl : L * B^2 ≤ h)
    (d : ℕ) (hd : 2 ≤ d) : h * (L*B)^d ≤ L * h^d := by
  have ll : 0 ≤ L := by linarith
  have bb : 0 ≤ B := by linarith
  have up : L * B ≤ h :=
    (mul_le_mul_of_nonneg_left (by nlinarith : B ≤ B^2) ll).trans hl
  have hh : 0 ≤ h := (mul_nonneg ll bb).trans up
  induction d, hd using Nat.le_induction with
  | base =>
    calc
      _ = L * h * (L * B^2) := by ring
      _ ≤ L * h * h := mul_le_mul_of_nonneg_left hl (mul_nonneg ll hh)
      _ = _ := by ring
  | succ d _ ih =>
    rw [pow_succ, pow_succ, ← mul_assoc h, ← mul_assoc L (h ^ d)]
    exact mul_le_mul ih up (by positivity) (by positivity)

section Row

variable [Fintype I] [DecidableEq I] [Fintype A]

/-- Fix the hint before summing over independent addresses. -/
private theorem fixed (T : Finset I) (w : I → A → ℝ) (C : ℝ)
    (hw : ∀ i a, 0 ≤ w i a) (cost : ∀ i, ∑ a, w i a ≤ C) :
    (∑ x : I → A, ∏ i ∈ T, w i (x i)) ≤
      C^T.card * (Fintype.card A : ℝ)^(Fintype.card I - T.card) := by
  let f := fun i (a : A) => if i ∈ T then w i a else 1
  calc
    _ = ∑ x : I → A, ∏ i, f i (x i) := by
      refine sum_congr rfl fun x _ => ?_
      simp only [f, prod_ite_mem, univ_inter]
    _ = ∏ i, ∑ a, f i a := (Fintype.prod_sum f).symm
    _ ≤ ∏ i, if i ∈ T then C else (Fintype.card A : ℝ) := by
      apply prod_le_prod
      · intro i _
        exact sum_nonneg fun a _ => by unfold f; split; exact hw i a; exact zero_le_one
      · intro i _
        by_cases h : i ∈ T
        · simpa [f,h] using cost i
        · simp [f,h]
    _ = _ := by
      rw [← T.prod_mul_prod_compl]
      have a : (∏ i ∈ T, if i ∈ T then C else (Fintype.card A : ℝ)) = C ^ T.card := by
        rw [← prod_const]
        exact prod_congr rfl fun i hi => if_pos hi
      have b : (∏ i ∈ Tᶜ, if i ∈ T then C else (Fintype.card A : ℝ)) =
          (Fintype.card A : ℝ)^Tᶜ.card := by
        rw [← prod_const]
        exact prod_congr rfl fun i hi => if_neg (mem_compl.mp hi)
      rw [a, b, card_compl]

/-- Each monomial has mean at most L. Degrees below two use the pointwise cap.
    Higher degrees can afford a sum over every possible hint. -/
theorem term (T : Finset I) (m : (I → A) → A) (w : A → I → A → ℝ) (L B : ℝ)
    (hl : 1 ≤ L) (hb : 1 ≤ B) (scale : L * B^2 ≤ Fintype.card A)
    (hw : ∀ b i a, 0 ≤ w b i a ∧ w b i a ≤ L)
    (cost : ∀ b i, ∑ a, w b i a ≤ L * B) :
    (∑ x : I → A, ∏ i ∈ T, w (m x) i (x i)) ≤ (Fintype.card (I → A) : ℝ) * L := by
  by_cases small : T.card ≤ 1
  · calc
      _ ≤ ∑ _x : I → A, L := by
        refine sum_le_sum fun x _ => ?_
        calc
          _ ≤ ∏ _i ∈ T, L :=
            prod_le_prod (fun i _ => (hw _ _ _).1) (fun i _ => (hw _ _ _).2)
          _ = L^T.card := prod_const _
          _ ≤ L := by simpa using pow_le_pow_right₀ hl small
      _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]
  have hd : 2 ≤ T.card := Nat.lt_of_not_ge small
  let h : ℝ := Fintype.card A
  calc
    _ ≤ ∑ x : I → A, ∑ b, ∏ i ∈ T, w b i (x i) := by
      refine sum_le_sum fun x _ => single_le_sum
        (f := fun b => ∏ i ∈ T, w b i (x i)) ?_ (mem_univ (m x))
      exact fun b _ => prod_nonneg fun i _ => (hw _ _ _).1
    _ ≤ ∑ _b : A, (L * B)^T.card * h^(Fintype.card I - T.card) := by
      rw [sum_comm]
      exact sum_le_sum fun b _ => fixed T (w b) (L * B) (fun i a => (hw b i a).1) (cost b)
    _ = h * (L * B)^T.card * h^(Fintype.card I - T.card) := by
      rw [sum_const, card_univ, nsmul_eq_mul, ← mul_assoc]
    _ ≤ L * h^T.card * h^(Fintype.card I - T.card) :=
      mul_le_mul_of_nonneg_right (high L B h hl hb scale _ hd) (by unfold h; positivity)
    _ = _ := by
      rw [mul_assoc, ← pow_add, Nat.add_sub_of_le (card_le_univ T), Fintype.card_fun,
        Nat.cast_pow, mul_comm]

/-- Uniform exponential moment of the score above one for a single row. -/
theorem row (m : (I → A) → A) (g : A → I → A → ℝ) (s B : ℝ)
    (hs : 0 ≤ s) (hb : 1 ≤ B) (scale : exp s * B^2 ≤ Fintype.card A)
    (unit : ∀ b i a, 0 ≤ g b i a ∧ g b i a ≤ 1)
    (cost : ∀ b i, ∑ a, g b i a ^ 2 ≤ B) :
    (∑ x : I → A, exp (s * ((∑ i, g (m x) i (x i)) - 1))) ≤
      (Fintype.card (I → A) : ℝ) * 4 ^ Fintype.card I := by
  let w := fun b i a => exp s * g b i a ^ 2
  have hw : ∀ b i a, 0 ≤ w b i a ∧ w b i a ≤ exp s := by
    intro b i a
    unfold w
    exact ⟨by positivity, mul_le_of_le_one_right (exp_pos s).le
      (pow_le_one₀ (unit b i a).1 (unit b i a).2)⟩
  have budget : ∀ b i, ∑ a, w b i a ≤ exp s * B := by
    intro b i
    unfold w
    rw [← Finset.mul_sum]
    exact mul_le_mul_of_nonneg_left (cost b i) (exp_pos s).le
  have l : 1 ≤ exp s := by simpa using exp_le_exp.mpr hs
  apply le_of_mul_le_mul_right _ (exp_pos s)
  let D := (univ : Finset I).powerset
  calc
    _ ≤ ∑ x : I → A, 2^Fintype.card I * ∑ T ∈ D, ∏ i ∈ T, w (m x) i (x i) := by
      rw [Finset.sum_mul]
      refine sum_le_sum fun x _ => ?_
      rw [← exp_add, mul_sub, mul_one, sub_add_cancel, Finset.mul_sum, expSum]
      calc
        _ ≤ ∏ i, 2 * (1 + w (m x) i (x i)) :=
          prod_le_prod (fun i _ => (exp_pos _).le)
            (fun i _ => scalar s _ (unit _ _ _).1 (unit _ _ _).2)
        _ = _ := by rw [prod_mul_distrib, prod_const, card_univ, prod_one_add]
    _ ≤ 2^Fintype.card I * ∑ _T ∈ D, (Fintype.card (I → A) : ℝ) * exp s := by
      rw [← Finset.mul_sum, sum_comm]
      refine mul_le_mul_of_nonneg_left (sum_le_sum fun T _ => ?_) (by positivity)
      exact term T m w _ _ l hb scale hw budget
    _ = _ := by
      unfold D
      rw [sum_const, card_powerset, card_univ, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat,
        show (4:ℝ) = 2*2 by norm_num, mul_pow]
      ring
end Row

section Array

variable [Fintype U] [DecidableEq U] [Fintype Z] [Fintype M]

/-- First take the product over rows at fixed advice. Sum over advice only once. -/
theorem array (advice : (U → Z) → M) (f : M → U → Z → ℝ) (C : ℝ)
    (bound : ∀ a u, (∑ z, exp (f a u z)) ≤ (Fintype.card Z : ℝ) * C) :
    (∑ x : U → Z, exp (∑ u, f (advice x) u (x u))) ≤
      (Fintype.card (U → Z) : ℝ) * (Fintype.card M * C ^ Fintype.card U) := by
  calc
    _ ≤ ∑ x : U → Z, ∑ a : M, ∏ u, exp (f a u (x u)) := by
      refine sum_le_sum fun x _ => ?_
      rw [expSum]
      exact single_le_sum (f := fun a => ∏ u, exp (f a u (x u)))
        (fun a _ => prod_nonneg fun _ _ => (exp_pos _).le) (mem_univ (advice x))
    _ ≤ ∑ _a : M, ∏ _u : U, (Fintype.card Z : ℝ) * C := by
      rw [sum_comm]
      refine sum_le_sum fun a _ => ?_
      rw [← Fintype.prod_sum (fun u z => exp (f a u z))]
      exact prod_le_prod (fun u _ => sum_nonneg fun z _ => (exp_pos _).le) (fun u _ => bound a u)
    _ = _ := by
      rw [sum_const, card_univ, nsmul_eq_mul, prod_const, card_univ, mul_pow,
        Fintype.card_fun, Nat.cast_pow]
      ring

/-- Uniform Jensen bound written using the tangent at the target. -/
private theorem tangent (f : Z → ℝ) (d : ℝ)
    (avg : (Fintype.card Z : ℝ) * d ≤ ∑ z, f z) :
    (Fintype.card Z : ℝ) * exp d ≤ ∑ z, exp (f z) := by
  have one : (Fintype.card Z : ℝ) ≤ ∑ z, (f z - d + 1) := by
    rw [sum_add_distrib, sum_sub_distrib, sum_const, sum_const, card_univ,
      nsmul_eq_mul, nsmul_eq_mul, mul_one]
    linarith
  calc
    _ ≤ (∑ z, (f z - d + 1)) * exp d := mul_le_mul_of_nonneg_right one (exp_pos _).le
    _ ≤ _ := by
      rw [Finset.sum_mul]
      refine sum_le_sum fun z _ => ?_
      simpa only [← exp_add, sub_add_cancel] using
        (mul_le_mul_of_nonneg_right (add_one_le_exp (f z - d)) (exp_pos d).le)

end Array

/-- The complete finite score bound. The decoder may depend on all addresses.
    Here even the hint can depend on the advice. The theorem needs only the
    aggregate excess δ over one per row, independent of how it is distributed. -/
theorem price [Fintype I] [DecidableEq I] [Fintype A] [Nonempty A]
    [Fintype U] [DecidableEq U] [Fintype M]
    (advice : (U → I → A) → M) (m : M → U → (I → A) → A)
    (g : M → U → A → I → A → ℝ) (s B δ : ℝ)
    (hs : 0 ≤ s) (hb : 1 ≤ B) (scale : exp s * B^2 ≤ Fintype.card A)
    (unit : ∀ a u b i j, 0 ≤ g a u b i j ∧ g a u b i j ≤ 1)
    (cost : ∀ a u b i, ∑ j, g a u b i j ^ 2 ≤ B)
    (aggregate : (Fintype.card (U → I → A) : ℝ) * (δ * Fintype.card U) ≤
      ∑ x : U → I → A, ∑ u, ((∑ i, g (advice x) u (m (advice x) u (x u)) i (x u i)) - 1)) :
    exp (s * (δ * Fintype.card U)) ≤
      Fintype.card M * ((4 : ℝ)^Fintype.card I)^Fintype.card U := by
  let f := fun a u (z : I → A) => s * ((∑ i, g a u (m a u z) i (z i)) - 1)
  have bd := array advice f (4^Fintype.card I)
    (fun a u => row (m a u) (g a u) s B hs hb scale (unit a u) (cost a u))
  have pos : 0 < (Fintype.card (U → I → A) : ℝ) := by positivity
  apply le_of_mul_le_mul_left _ pos
  refine le_trans (tangent (fun x => ∑ u, f (advice x) u (x u)) _ ?_) bd
  unfold f
  simp_rw [← Finset.mul_sum]
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left aggregate hs

#print axioms term
#print axioms row
#print axioms array
#print axioms price
end RowAdvice
