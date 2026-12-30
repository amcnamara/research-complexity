import Switched
import Charge

/-! Combine the swap equations and the single measurement of the
exceptional columns. Inputs are localized homogeneous row equations
on any visible group pair at the base price and each coordinate step. -/
namespace RankEstimate
open SwitchedRows Finset Module

variable {I G O P B W : Type*} [Fintype I] [Fintype G] [Fintype O]
variable [Fintype P] [Fintype B]
variable [AddCommGroup W] [Module ℝ W] [FiniteDimensional ℝ W]

theorem nonzero (X : Table I I) (hx : X ≠ 0) : pair X X ≠ 0 := by
  classical
  have one : ∃ i j, X i j ≠ 0 := by
    by_contra! h
    exact hx (funext (fun i => funext (fun j => h i j)))
  obtain ⟨i,j,h⟩ := one
  have e : 0 < X i j * X i j := mul_self_pos.mpr h
  have nn (a b : I) : 0 ≤ X a b * X a b := mul_self_nonneg _
  have u : X i j * X i j ≤ ∑ b, X i b * X i b :=
    single_le_sum (f := fun b => X i b * X i b) (fun b _ => nn _ b) (mem_univ j)
  exact (e.trans_le (u.trans (single_le_sum
    (f := fun a => ∑ b, X a b * X a b)
    (fun a _ => sum_nonneg fun b _ => nn a b) (mem_univ i)))).ne'

noncomputable def reading (l r : G) (X : Table I I) (Z : O → Table I I) :
    (G → O → ℝ) →ₗ[ℝ] ℝ where
  toFun a := ∑ o, (a l o + a r o) * pair X (Z o)
  map_add' a b := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro o _
    simp only [Pi.add_apply]
    ring
  map_smul' a b := by
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, mul_sum]
    apply sum_congr rfl
    intro o _
    ring

variable [DecidableEq I] [DecidableEq P]

noncomputable def price (t : P → ℝ) (ε : ℝ) (s : Option P) (i : P) :=
  match s with
  | none => t i
  | some j => t i + if j = i then ε else 0

/-- I indexes positions within a group, G groups, O pair orbits,
P unordered group pairs, B pairs of nonreference positions. -/
theorem estimate (F : (P → B → ℝ) →ₗ[ℝ] W) (left right : P → G)
    (A : Option P → G → O → ℝ) (C : Option P → P → O → ℝ)
    (t : P → ℝ) (ε : ℝ) (he : ε ≠ 0)
    (localized : ∀ x, F x = 0 → ∀ i, x i ≠ 0 →
      ∃ (X : Table I I) (Z : O → Table I I), X ≠ 0 ∧ balanced X ∧
      ∀ s : Option P, (∀ o u v, C s i o * Z o u v = 0) ∧
        ∃ l r : I → ℝ,
          row (price t ε s i) (-2) (-2) X +
          (∑ o, row (C s i o) (A s (left i) o) (A s (right i) o) (Z o)) =
            (fun u v => l u + r v)) :
    Fintype.card P * Fintype.card B ≤ finrank ℝ W +
      Fintype.card G * Fintype.card O * Fintype.card B := by
  have dim : finrank ℝ (G → O → ℝ) = Fintype.card G * Fintype.card O := by
    simp only [finrank_pi_fintype, finrank_pi, sum_const, card_univ, smul_eq_mul,
      finrank_self, mul_one]
  rw [← dim]
  apply RankCharge.steps F (A none) (fun j => A (some j)) t ε he
  intro x fx i nz
  obtain ⟨X,Z,hx,hb,obs⟩ := localized x fx i nz
  let l := reading (left i) (right i) X Z
  have val (s : Option P) : l (A s) = 2*(price t ε s i + 2)*pair X X := by
    obtain ⟨hz, u, v, eq⟩ := obs s
    exact (SwitchedRows.read X hb Z (price t ε s i) (C s i)
      (A s (left i)) (A s (right i)) u v hz eq).symm
  exact ⟨l, pair X X, nonzero X hx, val none, fun j => val (some j)⟩

#print axioms nonzero
#print axioms reading
#print axioms estimate

end RankEstimate
