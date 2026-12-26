import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Nat.Choose.Multinomial
import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Crossed products of an entrywise power, after dividing each row by
    its diagonal. No control on either orientation alone is required. -/

namespace Exchange
open Matrix Finset
variable {X J : Type} [Fintype X] [Fintype J]

omit [Fintype X] in
theorem crossed (u v : X → J → ℝ) (i j : X) :
    (∑ a, u i a * v j a) * (∑ b, u j b * v i b) =
    ∑ ab : J × J, (u i ab.1 * v i ab.2) * (v j ab.1 * u j ab.2) := by
  rw [Fintype.sum_prod_type, sum_mul]
  refine sum_congr rfl fun a _ => ?_
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => by ring

/-- A decomposition into J products on the sampled rows and columns
    requires at least the square root of the sample size. -/
theorem many (u v : X → J → ℝ) (f : X → X → ℝ) (δ : ℝ)
    (repr : ∀ i j, f i j = ∑ a, u i a * v j a)
    (diagonal : ∀ i, f i i = 1)
    (off : ∀ i j, j ≠ i → |f i j * f j i| ≤ δ)
    (hp : 0 ≤ δ) (small : (Fintype.card X : ℝ) * δ < 1) :
    Fintype.card X ≤ (Fintype.card J)^2 := by
  classical
  let A : Matrix X (J × J) ℝ := of fun i ab => u i ab.1 * v i ab.2
  let B : Matrix (J × J) X ℝ := of fun ab j => v j ab.1 * u j ab.2
  have h (i j : X) : (A * B) i j = f i j * f j i := by
    rw [repr, repr, crossed, Matrix.mul_apply]
    rfl
  have hd : (A * B).det ≠ 0 := by
    apply det_ne_zero_of_sum_row_lt_diag
    intro i
    calc
      _ ≤ ∑ _j ∈ univ.erase i, δ := sum_le_sum (fun j hj => by
        rw [Real.norm_eq_abs, h]
        exact off i j (mem_erase.mp hj).1)
      _ = ((univ.erase i).card : ℝ) * δ := by rw [sum_const, nsmul_eq_mul]
      _ ≤ (Fintype.card X : ℝ) * δ :=
        mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_univ _)) hp
      _ < 1 := small
      _ = _ := by simp [h, diagonal]
  have hr := (A * B).rank_of_isUnit
    ((A * B).isUnit_iff_isUnit_det.mpr (isUnit_iff_ne_zero.mpr hd))
  have bound := (rank_mul_le_left A B).trans (rank_le_card_width A)
  rw [hr, Fintype.card_prod, ← sq] at bound
  exact bound

/-- The globally nonnegative univariate polynomial used to pay for
    products. The exponent can be any positive even number. -/
theorem reserve (z : ℝ) (m : ℕ) (hm : 1 ≤ m) : 0 ≤ 1 + z + z^(2*m) := by
  rcases le_total (-1) z with hz | hz
  · rw [pow_mul]
    exact add_nonneg (by linarith) (pow_nonneg (sq_nonneg z) _)
  · have hb : -z ≤ (-z)^(2*m) :=
      le_self_pow₀ (by linarith : 1 ≤ -z) (by omega)
    rw [pow_mul, neg_sq, ← pow_mul] at hb
    linarith

variable [DecidableEq J]
open scoped Classical

/-- Which power monomials can occur with at most A active products? -/
noncomputable def sparse (J : Type) [Fintype J] [DecidableEq J] (t A : ℕ) :=
  (piAntidiag (univ : Finset J) t).filter fun k =>
    (univ.filter fun a => k a ≠ 0).card ≤ A

theorem restrictPower (x : J → ℝ) (t A : ℕ)
    (ha : (univ.filter fun a => x a ≠ 0).card ≤ A) :
    (∑ a, x a)^t = ∑ k ∈ sparse J t A, (Nat.multinomial univ k : ℝ) *
      ∏ a, (x a)^(k a) := by
  rw [sum_pow_eq_sum_piAntidiag]
  symm
  refine sum_subset (filter_subset _ _) ?_
  intro k hk hk'
  by_contra hn
  apply hk'
  refine mem_filter.mpr ⟨hk, (card_le_card ?_).trans ha⟩
  intro a ha'
  refine mem_filter.mpr ⟨mem_univ _, fun hx => hn ?_⟩
  have he := (mem_filter.mp ha').2
  exact mul_eq_zero_of_right _ (prod_eq_zero (mem_univ a) (by rw [hx, zero_pow he]))

/-- The entrywise power divided by its diagonal has the same sparse
    index set at every entry, even with arbitrary signed summands. -/
theorem sparseBound (u v : X → J → ℝ) (f : X → X → ℝ) (t A : ℕ) (δ : ℝ)
    (repr : ∀ i j, f i j = ∑ a, u i a * v j a)
    (active : ∀ i j, (univ.filter fun a => u i a * v j a ≠ 0).card ≤ A)
    (diag : ∀ i, f i i ≠ 0)
    (off : ∀ i j, j ≠ i → |(f i j)^t / (f i i)^t * ((f j i)^t / (f j j)^t)| ≤ δ)
    (hp : 0 ≤ δ) (small : (Fintype.card X : ℝ) * δ < 1) :
    Fintype.card X ≤ (sparse J t A).card^2 := by
  let S := sparse J t A
  let U : X → S → ℝ := fun i k =>
    (Nat.multinomial univ k.val : ℝ) * (∏ a, (u i a)^(k.val a)) / (f i i)^t
  let V : X → S → ℝ := fun j k => ∏ a, (v j a)^(k.val a)
  have fact (i j : X) : (f i j)^t / (f i i)^t = ∑ k, U i k * V j k := by
    conv_lhs => lhs; rw [repr i j, restrictPower _ t A (active i j), ← sum_coe_sort]
    rw [div_eq_mul_inv, sum_mul]
    refine sum_congr rfl fun k _ => ?_
    dsimp only [U, V]
    simp_rw [mul_pow, prod_mul_distrib, div_eq_mul_inv]
    ring
  have h := many U V (fun i j => (f i j)^t / (f i i)^t) δ fact
    (fun i => div_self (pow_ne_zero _ (diag i))) off hp small
  simpa only [S, Fintype.card_coe] using h

/-- Encode just the nonzero entries of each surviving exponent vector.
    Empty slots are allowed and zero exponents take no space. -/
theorem count (J : Type) [Fintype J] [DecidableEq J] (t A : ℕ) :
    (sparse J t A).card ≤ (Fintype.card J * t + 1)^A := by
  classical
  let S := sparse J t A
  let D := Fin A → Option (J × Fin t)
  have code (k : S) : ∃ c : D,
      (∀ a, k.val a ≠ 0 → ∃ i b, c i = some (a, b)) ∧
      (∀ i a b, c i = some (a, b) → k.val a = b.val + 1) := by
    obtain ⟨hs, ha⟩ := mem_filter.mp k.property
    let U := univ.filter fun a => k.val a ≠ 0
    have hc : Fintype.card U ≤ Fintype.card (Fin A) := by
      rw [Fintype.card_coe, Fintype.card_fin]
      exact ha
    obtain ⟨e⟩ := Function.Embedding.nonempty_of_card_le hc
    have expo (a : U) : k.val a.val - 1 < t := by
      have h := (mem_filter.mp a.property).2
      have hle : k.val a.val ≤ t := calc
        _ ≤ ∑ b, k.val b := single_le_sum (fun b _ => Nat.zero_le (k.val b)) (mem_univ _)
        _ = t := (mem_piAntidiag.mp hs).1
      omega
    let z : U → Option (J × Fin t) :=
      fun a => some (a.val, ⟨k.val a.val - 1, expo a⟩)
    refine ⟨Function.extend e z (fun _ => none), ?_, ?_⟩
    · intro a h
      let b : U := ⟨a, mem_filter.mpr ⟨mem_univ _, h⟩⟩
      exact ⟨e b, ⟨k.val a - 1, expo b⟩, e.injective.extend_apply z _ b⟩
    · intro i a b hc'
      by_cases he : ∃ x, e x = i
      · obtain ⟨x, rfl⟩ := he
        rw [e.injective.extend_apply] at hc'
        have hn := (mem_filter.mp x.property).2
        simp only [z, Option.some.injEq, Prod.mk.injEq] at hc'
        obtain ⟨rfl, rfl⟩ := hc'
        dsimp
        omega
      · rw [Function.extend_apply' _ _ _ he] at hc'
        contradiction
  choose c hc using code
  have inj : Function.Injective c := by
    have line (k l : S) (h : c k = c l) (a : J) (ha : k.val a ≠ 0) :
        k.val a = l.val a := by
      obtain ⟨i, b, hi⟩ := (hc k).1 a ha
      exact ((hc k).2 i a b hi).trans ((hc l).2 i a b (h ▸ hi)).symm
    intro k l h
    apply Subtype.ext
    funext a
    by_cases hk : k.val a ≠ 0
    · exact line k l h a hk
    by_cases hl : l.val a ≠ 0
    · exact (line l k h.symm a hl).symm
    exact (not_ne_iff.mp hk).trans (not_ne_iff.mp hl).symm
  simpa only [S, D, Fintype.card_coe, Fintype.card_fun, Fintype.card_option,
    Fintype.card_prod, Fintype.card_fin] using Fintype.card_le_of_injective c inj

#print axioms crossed
#print axioms many
#print axioms reserve
#print axioms restrictPower
#print axioms sparseBound
#print axioms count
end Exchange
