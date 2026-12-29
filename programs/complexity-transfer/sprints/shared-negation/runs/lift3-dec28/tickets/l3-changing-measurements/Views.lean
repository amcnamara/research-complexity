import Mathlib

namespace ChangingViews

variable {K X N Y : Type*} [Field K] [AddCommGroup X] [Module K X]
  [AddCommGroup N] [Module K N] [AddCommGroup Y] [Module K Y]

/-- A common linear decision tree may choose each form from the previous
    answers. Its leaf is still one coset for the forms on this path. -/
theorem leaf {l : ℕ} (ask : Fin l → X → X →ₗ[K] K)
    (past : ∀ i x y, (∀ j, j < i → ask j x x = ask j y y) → ask i x = ask i y)
    (x y : X) :
    (∀ i, ask i x x = ask i y y) ↔
    y - x ∈ ⨅ i, LinearMap.ker (ask i x) := by
  rw [Submodule.mem_iInf]
  simp only [LinearMap.mem_ker, map_sub, sub_eq_zero]
  constructor
  · intro agree i
    simpa only [past i x y (fun j _ => agree j)] using (agree i).symm
  · intro inLeaf i
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      have eq := past i x y ih
      rw [← eq, inLeaf i]

/-- A changed coordinate projection A with a feedback term in D,
    right side changed within D and erased equations with kernel J.
    All feasible names remain in the indicated small enlargement. -/
theorem localize (A : N →ₗ[K] Y) (D : Subspace K Y)
    {name target : N} {feedback offset : Y}
    (h : A name + feedback = A target + offset)
    (f : feedback ∈ D) (e : offset ∈ D) :
    name - target ∈ D.comap A := by
  rw [Submodule.mem_comap, map_sub]
  have eq : A name - A target = offset - feedback := by
    rw [sub_eq_sub_iff_add_eq_add, h, add_comm offset]
  rw [eq]
  exact D.sub_mem e f

theorem enlargement [FiniteDimensional K N] (A : N →ₗ[K] Y) (D : Subspace K Y)
    [FiniteDimensional K D] :
    Module.finrank K (D.comap A) ≤ Module.finrank K (LinearMap.ker A) +
      Module.finrank K D := by
  let f := A.comp (D.comap A).subtype
  have h := f.finrank_range_add_finrank_ker
  have a : LinearMap.range f ≤ D := by
    rintro _ ⟨u, rfl⟩
    exact u.property
  let inc : (LinearMap.ker f) →ₗ[K] (LinearMap.ker A) :=
    { toFun := fun u => ⟨u.val.val, u.property⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have inj : Function.Injective inc := by
    intro x y eq
    have same := congrArg (fun v : LinearMap.ker A => v.val) eq
    exact Subtype.ext (Subtype.ext same)
  have b := LinearMap.finrank_le_finrank_of_injective inj
  have c := Submodule.finrank_mono a
  exact h.symm.le.trans (by rw [add_comm]; exact Nat.add_le_add b c)

#print axioms leaf
#print axioms localize
#print axioms enlargement
end ChangingViews
