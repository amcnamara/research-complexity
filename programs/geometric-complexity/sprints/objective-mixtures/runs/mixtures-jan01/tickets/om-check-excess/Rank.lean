import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The dimension loss used for a projected lift and for both factor
spaces. The output can be an infinite space of evaluations. -/
namespace ExcessReview
open Module

theorem restricted {V W : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] [AddCommGroup W] [Module ℝ W]
    (f : V →ₗ[ℝ] W) (Y : Submodule ℝ V) :
    finrank ℝ Y ≤ finrank ℝ (Y.map f) + finrank ℝ (LinearMap.ker f) := by
  let K := LinearMap.ker (f.domRestrict Y)
  let toKer : K →ₗ[ℝ] LinearMap.ker f :=
    { toFun := fun x => ⟨x.val.val,x.property⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have hi : Function.Injective toKer :=
    fun _ _ h => Subtype.ext (Subtype.ext (congrArg (fun z : LinearMap.ker f => z.val) h))
  have bound := LinearMap.finrank_le_finrank_of_injective hi
  rw [← LinearMap.range_domRestrict]
  exact (f.domRestrict Y).finrank_range_add_finrank_ker.symm.le.trans
    (Nat.add_le_add_left bound _)

/-- Use the rank of evaluation on the entire opposite family, even when
the subspace Y is spanned by changes of only a few selected vectors. -/
theorem excess {V W : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] [AddCommGroup W] [Module ℝ W]
    (f : V →ₗ[ℝ] W) (Y : Submodule ℝ V) (r c : ℕ)
    (global_rank : finrank ℝ (LinearMap.range f) = r)
    (seen : finrank ℝ (Y.map f) ≤ c) :
    finrank ℝ Y ≤ c + (finrank ℝ V - r) := by
  have e := f.finrank_range_add_finrank_ker
  have h := restricted f Y
  omega

variable {p : ℕ} [Fact p.Prime]
abbrev Table (p : ℕ) := ZMod p × ZMod p → ℝ

def delta (d : ZMod p) : Table p →ₗ[ℝ] Table p where
  toFun X := fun i => X i - X (i.1 + d, i.2)
  map_add' := by intros; ext; simp; ring
  map_smul' := by intros; ext; simp [mul_sub]

def flat (p : ℕ) : (ZMod p → ℝ) →ₗ[ℝ] Table p where
  toFun x := fun i => x i.2
  map_add' := fun _ _ => rfl
  map_smul' := fun _ _ => rfl

/-- All nonzero translations have just one cycle per column. -/
theorem kernel (d : ZMod p) (hd : d ≠ 0) :
    LinearMap.ker (delta d) = LinearMap.range (flat p) := by
  ext X
  constructor
  · intro h
    have eq (i j : ZMod p) : X (i,j) = X (i+d,j) :=
      sub_eq_zero.mp (congrFun (LinearMap.mem_ker.mp h) (i,j))
    have step (n : ℕ) (j : ZMod p) : X (0,j) = X (n*d,j) := by
      induction n with
      | zero => simp
      | succ n ih =>
        rw [Nat.cast_succ,add_mul,one_mul]
        exact ih.trans (eq _ _)
    refine ⟨(fun j => X (0,j)),?_⟩
    funext i
    obtain ⟨i,j⟩ := i
    have H := step (i/d).val j
    rw [ZMod.natCast_zmod_val,div_mul_cancel₀ _ hd] at H
    exact H
  · rintro ⟨v,rfl⟩
    rw [LinearMap.mem_ker]
    funext i
    exact sub_self _

theorem kernel_dimension (d : ZMod p) (hd : d ≠ 0) :
    finrank ℝ (LinearMap.ker (delta d)) = p := by
  have hi : Function.Injective (flat p) := by
    intro u v h
    funext j
    exact congrFun h (0,j)
  rw [kernel d hd,LinearMap.finrank_range_of_inj hi,finrank_pi,ZMod.card]

theorem cross_rank (d : ZMod p) (hd : d ≠ 0) (Y : Submodule ℝ (Table p))
    (D : ℕ) (good : p^2 ≤ finrank ℝ Y + D) :
    p^2 ≤ finrank ℝ (Y.map (delta d)) + p + D := by
  have h := restricted (delta d) Y
  rw [kernel_dimension d hd] at h
  omega

theorem exact_rank (d : ZMod p) (hd : d ≠ 0) :
    finrank ℝ (LinearMap.range (delta d)) + p = p^2 := by
  have h := (delta d).finrank_range_add_finrank_ker
  rw [kernel_dimension d hd] at h
  simpa only [Table,finrank_pi,Fintype.card_prod,ZMod.card,pow_two] using h

#print axioms restricted
#print axioms excess
#print axioms kernel
#print axioms kernel_dimension
#print axioms cross_rank
#print axioms exact_rank

end ExcessReview
