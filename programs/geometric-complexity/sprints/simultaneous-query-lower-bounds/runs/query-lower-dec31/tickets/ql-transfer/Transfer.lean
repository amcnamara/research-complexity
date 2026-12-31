import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic

/-! Linear recovery on a subspace and passage from mean to worst support.
The table space V, coefficient space B and matrix space M may be arbitrary
finite-dimensional real vector spaces. For the sign application take H to be
the singleton embedding and R the residual after singleton projection. -/

noncomputable section
namespace QueryTransfer
open Module LinearMap Finset

section Factor
variable {B V M : Type*}
  [AddCommGroup B] [Module ℝ B]
  [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup M] [Module ℝ M] [FiniteDimensional ℝ M]

/-- The recovered space, before choosing any coefficients. -/
def recovered (A : B →ₗ[ℝ] V) (H : M →ₗ[ℝ] V) : Submodule ℝ M :=
  (range A).comap H

omit [FiniteDimensional ℝ M] in
theorem rankDrop (A : B →ₗ[ℝ] V) (H : M →ₗ[ℝ] V) (R : V →ₗ[ℝ] V)
    (inj : Function.Injective H) (residual : ker R = range H) :
    finrank ℝ (range (R.comp A)) + finrank ℝ (recovered A H) =
      finrank ℝ (range A) := by
  have h := (R.domRestrict (range A)).finrank_range_add_finrank_ker
  rw [range_domRestrict, ← range_comp, ker_domRestrict, residual,
    ← Submodule.finrank_map_subtype_eq,
    Submodule.map_comap_subtype, inf_comm] at h
  have e := (Submodule.equivMapOfInjective H inj (recovered A H)).finrank_eq
  unfold recovered at e
  rw [Submodule.map_comap_eq] at e
  rw [recovered, e]
  exact h

omit [FiniteDimensional ℝ M] in
/-- The same linear measurements work simultaneously at every table entry. -/
theorem realize (A : B →ₗ[ℝ] V) (H : M →ₗ[ℝ] V) :
    ∃ D : recovered A H →ₗ[ℝ] B, ∀ w, A (D w) = H w := by
  obtain ⟨g, hg⟩ := A.rangeRestrict.exists_rightInverse_of_surjective
    (range_rangeRestrict A)
  let l : recovered A H →ₗ[ℝ] range A :=
    H.restrict (fun _ hw => hw)
  refine ⟨g.comp l, fun w => ?_⟩
  exact congrArg Subtype.val (LinearMap.congr_fun hg (l w))

omit [FiniteDimensional ℝ V] in
/-- Recovery can yield more linear directions than requested. -/
theorem converse (A : B →ₗ[ℝ] V) (H : M →ₗ[ℝ] V)
    (E : Submodule ℝ M) (D : E →ₗ[ℝ] B) (h : ∀ w : E, A (D w) = H w) :
    finrank ℝ E ≤ finrank ℝ (recovered A H) := by
  apply Submodule.finrank_mono
  intro w hw
  exact ⟨D ⟨w, hw⟩, h ⟨w, hw⟩⟩

end Factor

section Signs
variable {I J : Type*} [Fintype I]

def sign (x : I → Bool) (i : I) : ℝ := if x i then 1 else -1

theorem orthogonalSigns [DecidableEq I] (i k : I) :
    ∑ x : I → Bool, sign x i * sign x k =
    if i = k then (Fintype.card (I → Bool) : ℝ) else 0 := by
  by_cases hik : i = k
  · subst k
    rw [if_pos rfl]
    have sq (x : I → Bool) : sign x i * sign x i = 1 := by unfold sign; split <;> norm_num
    simp [sq]
  rw [if_neg hik]
  let flip := fun (x : I → Bool) (j : I) => if j = i then !(x j) else x j
  have inv : Function.Involutive flip := by
    intro x
    funext j
    by_cases h : j = i <;> simp [flip, h]
  let e := inv.toPerm
  let f := fun (x : I → Bool) => sign x i * sign x k
  have neg (x) : f (e x) = - f x := by
    change sign (flip x) i * sign (flip x) k = - (sign x i * sign x k)
    unfold sign
    simp [flip, Ne.symm hik]
    split <;> split <;> norm_num <;> simp_all
  have h := Equiv.sum_comp e f
  simp_rw [neg, Finset.sum_neg_distrib] at h
  change ∑ x, f x = 0
  linarith

def embed : (I → J → ℝ) →ₗ[ℝ] ((I → Bool) → J → ℝ) where
  toFun w x j := ∑ i, sign x i * w i j
  map_add' a b := by ext; simp [mul_add, sum_add_distrib]
  map_smul' a b := by ext; simp [mul_sum, mul_left_comm]

variable [DecidableEq I]

def extract : ((I → Bool) → J → ℝ) →ₗ[ℝ] (I → J → ℝ) where
  toFun f i j := (Fintype.card (I → Bool) : ℝ)⁻¹ * ∑ x, sign x i * f x j
  map_add' a b := by ext; simp [mul_add, sum_add_distrib]
  map_smul' a b := by ext; simp [mul_sum, mul_left_comm]

theorem extract_embed (w : I → J → ℝ) : extract (embed w) = w := by
  classical
  funext i j
  change (Fintype.card (I → Bool) : ℝ)⁻¹ *
    ∑ x, sign x i * (∑ k, sign x k * w k j) = w i j
  have expand (x : I → Bool) : sign x i * (∑ k, sign x k * w k j) =
      ∑ k, (sign x i * sign x k) * w k j := by rw [mul_sum]; simp [mul_assoc]
  simp_rw [expand]
  rw [sum_comm]
  simp_rw [← sum_mul, orthogonalSigns]
  have hp : (Fintype.card (I → Bool) : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  simp [ite_mul, hp, ← mul_assoc]

def residual : ((I → Bool) → J → ℝ) →ₗ[ℝ] ((I → Bool) → J → ℝ) :=
  LinearMap.id - embed.comp extract

theorem singletonKernel :
    ker (residual (I := I) (J := J)) = LinearMap.range embed := by
  ext f
  rw [mem_ker]
  change f - embed (extract f) = 0 ↔ _
  rw [sub_eq_zero]
  constructor
  · intro h
    exact ⟨extract f, h.symm⟩
  · rintro ⟨w, rfl⟩
    rw [extract_embed]

theorem signDrop [Fintype J] {B : Type*} [AddCommGroup B] [Module ℝ B]
    (A : B →ₗ[ℝ] ((I → Bool) → J → ℝ)) :
    finrank ℝ (range (residual.comp A)) + finrank ℝ (recovered A embed) =
      finrank ℝ (range A) :=
  rankDrop A embed residual (Function.LeftInverse.injective extract_embed) singletonKernel

#print axioms signDrop
end Signs

section Mean
variable {α : Type*} [DecidableEq α] [Fintype α]

/-- Complement pairing in the shatterer of a strict majority. -/
theorem majority (A : Finset (Finset α)) (h : Fintype.card (Finset α) < 2 * A.card) :
    ∃ s, Fintype.card α ≤ 2 * s.card ∧ A.Shatters s := by
  by_contra! hc
  let f : Finset α → Finset α := fun s => sᶜ
  have inj : Function.Injective f := by
    intro a b e
    simpa [f] using congrArg f e
  have dis : Disjoint A.shatterer (A.shatterer.image f) := by
    rw [disjoint_left]
    intro a ha hb
    obtain ⟨b, hb', rfl⟩ := mem_image.mp hb
    have aux (x : Finset α) (hx : x ∈ A.shatterer) : 2 * x.card < Fintype.card α := by
      by_contra! hn
      exact hc x hn (mem_shatterer.mp hx)
    have h₁ := aux b hb'
    have h₂ := aux (f b) ha
    dsimp [f] at h₂
    rw [card_compl] at h₂
    omega
  have hsub := card_le_univ (A.shatterer ∪ A.shatterer.image f)
  rw [card_union_of_disjoint dis, card_image_of_injective _ inj] at hsub
  have := A.card_le_card_shatterer
  omega

/-- The active-vector count can be any nonnegative charge per sign word.
On a large coordinate set, *every* pattern has a cheap extension. -/
theorem cheapExtensions (c : Finset α → ℝ) (h : ∀ x, 0 ≤ c x) (b : ℝ)
    (mean : ∑ x, c x ≤ Fintype.card (Finset α) * b) :
    ∃ s : Finset α, Fintype.card α ≤ 2 * s.card ∧
      ∀ t ⊆ s, ∃ x : Finset α, c x ≤ 2 * b ∧ s ∩ x = t := by
  let A := univ.filter (fun x => c x ≤ 2 * b)
  let D := univ.filter (fun x => ¬ c x ≤ 2 * b)
  have count : A.card + D.card = Fintype.card (Finset α) := by
    simpa [A, D] using sum_filter_add_sum_filter_not (univ : Finset (Finset α))
      (fun x => c x ≤ 2 * b) (fun _ => (1 : ℕ))
  have pos : 0 < Fintype.card (Finset α) := Fintype.card_pos
  have hb : 0 ≤ b := by
    by_contra! hneg
    have f := mul_neg_of_pos_of_neg (show (0:ℝ) < Fintype.card (Finset α) by exact_mod_cast pos) hneg
    exact (not_lt_of_ge ((sum_nonneg fun x _ => h x).trans mean)) f
  have large : Fintype.card (Finset α) < 2 * A.card := by
    by_contra! hsmall
    have hd : D.Nonempty := card_pos.mp (by omega)
    have lt := sum_lt_sum_of_nonempty hd (f := fun _ => 2 * b) (g := c)
      (fun x hx => lt_of_not_ge (mem_filter.mp hx).2)
    have upper := sum_le_sum_of_subset_of_nonneg (subset_univ D) (f := c) (fun x _ _ => h x)
    rw [sum_const, nsmul_eq_mul] at lt
    have hsize : (Fintype.card (Finset α) : ℝ) ≤ 2 * D.card := by
      exact_mod_cast (show Fintype.card (Finset α) ≤ 2 * D.card by omega)
    linarith [mul_le_mul_of_nonneg_right hsize hb]
  obtain ⟨s, hs, hA⟩ := majority A large
  refine ⟨s, hs, fun t ht => ?_⟩
  obtain ⟨x, hx, eq⟩ := hA ht
  exact ⟨x, (mem_filter.mp hx).2, eq⟩

end Mean
#print axioms rankDrop
#print axioms realize
#print axioms converse
#print axioms cheapExtensions
end QueryTransfer
