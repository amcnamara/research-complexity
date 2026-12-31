import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.Linarith

/- The two finite obstructions for the retained payment blocks. J indexes
   generators and C indexes the rising copies of each generator. Only the
   bound with nonzero multiplier of each such copy enters 'block'. -/
namespace CrossingAudit

open Finset
variable {J C D : Type} [Fintype J] [Fintype C] [DecidableEq D]

/-- Even if every bad block discards s active copies of the same generator,
    there is a different clean block for each generator. -/
theorem matchClean (block : J → C → D) (bad : Finset D)
    (s B : ℕ) (hs : 0 < s)
    (many : s * (B + 3 * Fintype.card J) ≤ Fintype.card C)
    (loss : bad.card ≤ B + 2 * Fintype.card J)
    (cap : ∀ j u, #{c : C | block j c = u} ≤ s) :
    ∃ r : J → D, Function.Injective r ∧
      (∀ j, r j ∉ bad) ∧ ∀ j, ∃ c, block j c = r j := by
  let clean := fun j => (univ.image (block j)) \ bad
  have avail (j : J) : Fintype.card J ≤ (clean j).card := by
    have h := card_le_mul_card_image (f := block j) univ s (fun u _ => cap j u)
    rw [card_univ] at h
    have a := Nat.le_of_mul_le_mul_left (many.trans h) hs
    exact le_trans (by omega : Fintype.card J ≤ (univ.image (block j)).card - bad.card)
      (le_card_sdiff _ _)
  have hall : ∀ S : Finset J, S.card ≤ (S.biUnion clean).card := by
    intro S
    rcases S.eq_empty_or_nonempty with hempty | ⟨j, hj⟩
    · simp [hempty]
    · exact (S.card_le_univ.trans (avail j)).trans
        (card_le_card (subset_biUnion_of_mem clean hj))
  obtain ⟨r, hr, hmem⟩ := (all_card_le_biUnion_card_iff_existsInjective' clean).mp hall
  refine ⟨r, hr, fun j => (mem_sdiff.mp (hmem j)).2, ?_⟩
  intro j
  obtain ⟨c, _, hc⟩ := mem_image.mp (mem_sdiff.mp (hmem j)).1
  exact ⟨c, hc⟩

variable [DecidableEq J]

/-- The square submatrix on the selected blocks r. -/
noncomputable def minor {R : Type} [CommRing R] (block : J → C → D) (r : J → D)
    (w : J × C → R) : Matrix J J R :=
  Matrix.of fun i j => ∑ c, if block j c = r i then w (j,c) else 0

open MvPolynomial

noncomputable def witness (block : J → C → D) (r : J → D) :
    MvPolynomial (J × C) ℝ :=
  (minor block r (fun a => (X a : MvPolynomial (J × C) ℝ)^2)).det

theorem evalWitness (block : J → C → D) (r : J → D) (x : J × C → ℝ) :
    eval x (witness block r) = (minor block r (fun a => (x a)^2)).det := by
  rw [witness, RingHom.map_det, RingHom.mapMatrix_apply]
  congr 1
  ext i j
  simp [minor, map_sum, apply_ite (eval x)]

/-- A different specialization is used for each proof of nonvanishing.
    This specialization is not the common choice of slopes. -/
theorem witness_ne_zero (block : J → C → D) (r : J → D)
    (hr : Function.Injective r) (hit : ∀ j, ∃ c, block j c = r j) :
    witness block r ≠ 0 := by
  classical
  choose c hc using hit
  let x : J × C → ℝ := fun a => if a.2 = c a.1 then 1 else 0
  have I : minor block r (fun a => (x a)^2) = 1 := by
    ext i j
    rw [minor, Matrix.of_apply, sum_eq_single (c j)]
    · simp [x, hc, Matrix.one_apply, hr.eq_iff, eq_comm]
    · intro t _ h
      simp [x, h]
    · simp
  intro h
  have e := evalWitness block r x
  rw [h, map_zero, I, Matrix.det_one] at e
  exact zero_ne_one e

/-- Simultaneous choice for any finite family of partitions, including
    every partition of the physical rows. The common positive rescaling
    may be as small as needed for the height interval. -/
theorem simultaneous {P : Type} [Fintype P]
    (block : P → J → C → D) (bad : P → Finset D)
    (s B : ℕ) (hs : 0 < s)
    (many : s * (B + 3 * Fintype.card J) ≤ Fintype.card C)
    (loss : ∀ p, (bad p).card ≤ B + 2 * Fintype.card J)
    (cap : ∀ p j u, #{c : C | block p j c = u} ≤ s) :
    ∃ a : J × C → ℝ, (∀ i, 0 < a i) ∧
      ∀ p, ∃ r : J → D, Function.Injective r ∧ (∀ j, r j ∉ bad p) ∧
        ∀ τ : ℝ, 0 < τ →
          Function.Injective (minor (block p) r (fun i => τ * a i)).mulVec := by
  classical
  choose r hr clean hit using
    fun p => matchClean (block p) (bad p) s B hs many (loss p) (cap p)
  let q : MvPolynomial (J × C) ℝ :=
    (∏ i : J × C, X i) * ∏ p, witness (block p) (r p)
  have qne : q ≠ 0 := by
    apply mul_ne_zero
    · exact prod_ne_zero_iff.mpr (fun i _ => X_ne_zero i)
    · exact prod_ne_zero_iff.mpr
        (fun p _ => witness_ne_zero _ _ (hr p) (hit p))
  obtain ⟨x, hx⟩ : ∃ x : J × C → ℝ, eval x q ≠ 0 := by
    by_contra! contra
    exact qne (MvPolynomial.funext fun x => by rw [contra, map_zero])
  simp only [q, map_mul, map_prod, eval_X, evalWitness] at hx
  have pos : ∀ i : J × C, 0 < x i ^ 2 :=
    fun i => sq_pos_of_ne_zero (prod_ne_zero_iff.mp (left_ne_zero_of_mul hx) i (mem_univ i))
  refine ⟨fun i => x i ^ 2, pos, fun p => ⟨r p, hr p, clean p, ?_⟩⟩
  intro τ hτ
  have scale : minor (block p) (r p) (fun i => τ * x i ^ 2) =
      τ • minor (block p) (r p) (fun i => x i ^ 2) := by
    ext i j
    simp [minor, mul_sum, mul_ite]
  rw [scale, Matrix.mulVec_injective_iff_isUnit, Matrix.isUnit_iff_isUnit_det,
    isUnit_iff_ne_zero, Matrix.det_smul]
  exact mul_ne_zero (pow_ne_zero _ hτ.ne')
    (prod_ne_zero_iff.mp (right_ne_zero_of_mul hx) p (mem_univ p))

#print axioms matchClean
#print axioms witness_ne_zero
#print axioms simultaneous

end CrossingAudit
