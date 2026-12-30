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

/-- I indexes positions within a group, G internal coefficient copies,
O pair orbits, P unordered group pairs, B pairs of nonreference positions.
This abstract implication permits the same copy for left and right.
The actual geometric application is via byDistance below. -/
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

/-- Under the circular stabilizer the internal coefficient is the same
in every group, and every pair has a distance. At a given distance
different group pairs have different tags. Allocate one copy per tag
and specialize the step equations without increasing the rank of F. -/
theorem byDistance {D : Type*} [DecidableEq D] [DecidableEq G]
    (F : (P → B → ℝ) →ₗ[ℝ] W) (dist : P → D) (tag : P → G)
    (unique : ∀ i j, dist i = dist j → tag i = tag j → i = j)
    (A : Option D → O → ℝ) (C : Option D → D → O → ℝ)
    (t : D → ℝ) (ε : ℝ) (he : ε ≠ 0)
    (localized : ∀ x, F x = 0 → ∀ i, x i ≠ 0 →
      ∃ (X : Table I I) (Z : O → Table I I), X ≠ 0 ∧ balanced X ∧
      ∀ s : Option D, (∀ o u v, C s (dist i) o * Z o u v = 0) ∧
        ∃ l r : I → ℝ,
          row (price t ε s (dist i)) (-2) (-2) X +
          (∑ o, row (C s (dist i) o) (A s o) (A s o) (Z o)) =
            (fun u v => l u + r v)) :
    Fintype.card P * Fintype.card B ≤ finrank ℝ W +
      Fintype.card G * Fintype.card O * Fintype.card B := by
  let select : Option P → G → Option D
    | none, _ => none
    | some j, g => if tag j = g then some (dist j) else none
  have specialize (s : Option P) (i : P) :
      price t ε (select s (tag i)) (dist i) = price (t ∘ dist) ε s i := by
    cases s with
    | none => rfl
    | some j =>
      by_cases ji : j = i
      · subst j; simp [price, select]
      by_cases h : tag j = tag i
      · have d : dist j ≠ dist i := fun e => ji (unique j i e h)
        simp [price, select, h, d, ji]
      · simp [price, select, h, ji]
  apply estimate (I := I) F tag tag (fun s g => A (select s g))
      (fun s i => C (select s (tag i)) (dist i)) (t ∘ dist) ε he
  intro x fx i nz
  obtain ⟨X,Z,hx,hb,obs⟩ := localized x fx i nz
  refine ⟨X,Z,hx,hb,?_⟩
  intro s
  rw [← specialize s i]
  exact obs (select s (tag i))

#print axioms byDistance

end RankEstimate
