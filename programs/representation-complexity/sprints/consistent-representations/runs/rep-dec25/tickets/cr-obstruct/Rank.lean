import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Module Submodule

namespace CountGrid

variable {E : Type} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

/-- The first dependent prefix of a finite-dimensional sequence. -/
lemma firstDep (x : ℕ → E) :
    ∃ b ≤ finrank ℝ E, LinearIndependent ℝ (fun i : Fin b => x i) ∧
      x b ∈ span ℝ (Set.range fun i : Fin b => x i) := by
  classical
  have h : ∃ b, ¬ LinearIndependent ℝ (fun i : Fin (b+1) => x i) := by
    refine ⟨finrank ℝ E, fun h => ?_⟩
    have := h.fintype_card_le_finrank
    rw [Fintype.card_fin] at this
    omega
  let b := Nat.find h
  have hi : LinearIndependent ℝ (fun i : Fin b => x i) := by
    by_cases hb : b = 0
    · rw [hb]
      exact linearIndependent_empty_type
    obtain ⟨k,hk⟩ := Nat.exists_eq_succ_of_ne_zero hb
    rw [hk]
    exact not_not.mp (Nat.find_min h (show k < b by omega))
  refine ⟨b, by simpa using hi.fintype_card_le_finrank, hi, ?_⟩
  by_contra hn
  exact Nat.find_spec h (linearIndependent_fin_succ'.mpr ⟨hi, hn⟩)

omit [FiniteDimensional ℝ E] in
lemma inPrefix (x : ℕ → E) {b : ℕ}
    (hb : x b ∈ span ℝ (Set.range fun i : Fin b => x i))
    (i : ℕ) (h : i ≤ b) : x i ∈ span ℝ (Set.range fun i : Fin b => x i) := by
  rcases h.eq_or_lt with e | e
  · exact e.symm ▸ hb
  · exact subset_span ⟨⟨i, e⟩, rfl⟩

/-- A finite stretch of zero readings forces zero forever. -/
lemma propagate (x : ℕ → E) (T : E →ₗ[ℝ] E) (update : ∀ i, T (x i) = x (i+1))
    (read : E →ₗ[ℝ] ℝ) (hz : ∀ i < finrank ℝ E, read (x i) = 0) :
    ∀ i, read (x i) = 0 := by
  obtain ⟨b, le, _, hb⟩ := firstDep x
  let p := span ℝ (Set.range fun i : Fin b => x i)
  have stable : p ≤ comap T p := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    change T (x i) ∈ p
    rw [update]
    exact inPrefix x hb _ i.isLt
  have test : p ≤ LinearMap.ker read := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact LinearMap.mem_ker.mpr (hz i (lt_of_lt_of_le i.isLt le))
  intro i
  apply LinearMap.mem_ker.mp
  apply test
  induction i with
  | zero => exact inPrefix x hb _ (Nat.zero_le b)
  | succ i ih =>
    rw [← update]
    exact stable ih

/-- Pull a positive bilinear form back along an orbit, and track a decreasing
affine target beside it. No assumptions on eigenvalues or invertibility. -/
theorem orbitBound (T : E →ₗ[ℝ] E) (v : E)
    (Q : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (pos : ∀ y, 0 ≤ Q y y) (N K : ℕ)
    (matchSq : ∀ i < N, Q ((T ^ i) v) ((T ^ i) v) = (K : ℝ) - i) :
    N < finrank ℝ E * finrank ℝ E + 2 := by
  let A : ((E →ₗ[ℝ] E →ₗ[ℝ] ℝ) × ℝ × ℝ) →ₗ[ℝ] ((E →ₗ[ℝ] E →ₗ[ℝ] ℝ) × ℝ × ℝ) :=
    { toFun := fun z => (z.1.compl₁₂ T T, z.2.1 - z.2.2, z.2.2)
      map_add' := by
        intro x y
        ext <;> simp [LinearMap.compl₁₂_apply]
        ring
      map_smul' := by
        intro a x
        ext <;> simp [LinearMap.compl₁₂_apply, mul_sub] }
  let read : ((E →ₗ[ℝ] E →ₗ[ℝ] ℝ) × ℝ × ℝ) →ₗ[ℝ] ℝ :=
    { toFun := fun z => z.1 v v - z.2.1
      map_add' := by intros; simp; ring
      map_smul' := by intros; simp [mul_sub] }
  let f : ℕ → ((E →ₗ[ℝ] E →ₗ[ℝ] ℝ) × ℝ × ℝ) := fun i => (Q.compl₁₂ (T ^ i) (T ^ i), (K : ℝ) - i, 1)
  have update : ∀ i, A (f i) = f (i+1) := by
    intro i
    change ((Q.compl₁₂ (T ^ i) (T ^ i)).compl₁₂ T T, (K : ℝ) - i - 1, (1:ℝ)) = _
    simp [f, pow_succ, sub_add_eq_sub_sub]
    rfl
  have dim : finrank ℝ ((E →ₗ[ℝ] E →ₗ[ℝ] ℝ) × ℝ × ℝ) = finrank ℝ E * finrank ℝ E + 2 := by
    simp [finrank_prod, finrank_linearMap, finrank_self]
  by_contra hn
  replace hn := Nat.le_of_not_gt hn
  have hz : ∀ i < finrank ℝ ((E →ₗ[ℝ] E →ₗ[ℝ] ℝ) × ℝ × ℝ), read (f i) = 0 := by
    intro i hi
    rw [dim] at hi
    exact sub_eq_zero.mpr (matchSq i (lt_of_lt_of_le hi hn))
  letI := Module.finite_of_finrank_pos (show 0 < finrank ℝ ((E →ₗ[ℝ] E →ₗ[ℝ] ℝ) × ℝ × ℝ) by
    rw [dim]
    omega)
  have endval := propagate f A update read hz (K+1)
  change Q ((T ^ (K+1)) v) ((T ^ (K+1)) v) - ((K : ℝ) - ↑(K + 1)) = 0 at endval
  push_cast at endval
  linarith [pos ((T ^ (K+1)) v)]

/-- A rank factorization of a square block of a vector Hankel matrix gives
an orbit for the first column's values over the observed interval only. -/
theorem realize {Z : Type} [AddCommGroup Z] [Module ℝ Z]
    (x : ℕ → E) (Y : ℕ → E →ₗ[ℝ] Z) (h : ℕ → Z) (N : ℕ)
    (size : finrank ℝ E < N) (block : ∀ i < N, ∀ j < N, Y j (x i) = h (i+j)) :
    ∃ T : E →ₗ[ℝ] E, ∀ j < N, (Y 0) ((T ^ j) (x 0)) = h j := by
  obtain ⟨b, le, hi, hb⟩ := firstDep x
  let p := span ℝ (Set.range fun i : Fin b => x i)
  let basis := Basis.span hi
  obtain ⟨T, hT⟩ := (basis.constr ℝ (fun i : Fin b => x (i.val + 1))).exists_extend
  have onBasis (i : Fin b) : T (x i) = x (i.val+1) := by
    have he := LinearMap.congr_fun hT (basis i)
    rw [Basis.constr_basis] at he
    change T (↑(basis i)) = _ at he
    rw [show (↑(basis i) : E) = x i from Basis.span_apply hi i] at he
    exact he
  have stable : p ≤ comap T p := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    change T (x i) ∈ p
    rw [onBasis]
    exact inPrefix x hb _ i.isLt
  have eqs (j : ℕ) (hj : j + 1 < N) :
      Set.EqOn (Y (j + 1)) ((Y j).comp T) (p : Set E) := by
    apply LinearMap.eqOn_span
    rintro _ ⟨i, rfl⟩
    change Y (j+1) (x i) = Y j (T (x i))
    rw [onBasis, block _ (by omega) _ hj, block _ (by omega) _ (by omega),
      Nat.add_right_comm i.val 1 j, Nat.add_assoc]
  have lift (j : ℕ) (hj : j < N) : ∀ u ∈ p, Y 0 ((T ^ j) u) = Y j u := by
    induction j with
    | zero => intros; rfl
    | succ j ih =>
      intro u hu
      rw [pow_succ]
      change Y 0 ((T ^ j) (T u)) = _
      exact (ih (by omega) (T u) (stable hu)).trans (eqs j hj hu).symm
  refine ⟨T, fun j hj => ?_⟩
  rw [lift j hj (x 0) (inPrefix x hb _ (Nat.zero_le b)), block 0 (by omega) j hj, zero_add]

/-- No coordinate bound on the vector and no regularity of its entries.
The rank cost is the dimension of the row features shared by all outputs. -/
theorem hankelBound {I : Type} [Fintype I]
    (x : ℕ → E) (Y : ℕ → E →ₗ[ℝ] (I → ℝ)) (h : ℕ → I → ℝ) (N K : ℕ)
    (block : ∀ i < N, ∀ j < N, Y j (x i) = h (i+j))
    (norm : ∀ j < N, ∑ a, (h j a)^2 = (K : ℝ) - j) :
    N < finrank ℝ E * finrank ℝ E + 2 := by
  rcases lt_or_ge (finrank ℝ E) N with hsize | hsize
  · obtain ⟨T, out⟩ := realize x Y h N hsize block
    let Q : E →ₗ[ℝ] E →ₗ[ℝ] ℝ := LinearMap.mk₂ ℝ
      (fun u v => ∑ a, Y 0 u a * Y 0 v a)
      (by intros; simp [add_mul, Finset.sum_add_distrib])
      (by intros; simp [mul_assoc, Finset.mul_sum])
      (by intros; simp [mul_add, Finset.sum_add_distrib])
      (by intros; simp [mul_left_comm, Finset.mul_sum])
    refine orbitBound T (x 0) Q ?_ N K ?_
    · intro y
      exact Finset.sum_nonneg fun a _ => mul_self_nonneg (Y 0 y a)
    · intro i hi
      change ∑ a, (Y 0 ((T ^ i) (x 0))) a * (Y 0 ((T ^ i) (x 0))) a = _
      simp only [out i hi, ← pow_two]
      exact norm i hi
  · have := Nat.le_mul_self (finrank ℝ E)
    omega

/-- Each shift in the grid is a linear combination of L arrays with row
factorizations of dimension D. This includes choosing a basis among shifts.
The block identity only needs the indicated opposite translations. -/
theorem shiftBound {I : Type} [Fintype I] (N D L : ℕ)
    (g : ℕ → ℕ → I → ℝ)
    (norm : ∀ a < 2*N, ∀ b < 2*N, ∑ k, (g a b k)^2 = (a : ℝ) + b)
    (X : Fin L → ℕ → Fin D → ℝ)
    (Y : Fin L → ℕ → (Fin D → ℝ) →ₗ[ℝ] (I → ℝ)) (w : ℕ → Fin L → ℝ)
    (shifts : ∀ s < N, ∀ i < N, ∀ j < N,
      ∑ l, w s l • Y l j (X l i) = g (2*N-2-i-s) (j+s)) :
    N < L * D * (L * D) + 2 := by
  let x := fun i l => X l i
  let y := fun j => ∑ l : Fin L, w j l •
    (Y l (N-1-j)).comp (LinearMap.proj l : (Fin L → Fin D → ℝ) →ₗ[ℝ] (Fin D → ℝ))
  let h := fun k => g (2*N-2-k) (N-1)
  have block : ∀ i < N, ∀ j < N, y j (x i) = h (i+j) := by
    intro i hi j hj
    simp only [y, LinearMap.sum_apply, LinearMap.smul_apply, LinearMap.comp_apply,
      LinearMap.proj_apply, x]
    rw [shifts j hj i hi _ (by omega), Nat.sub_add_cancel (show j ≤ N-1 by omega),
      Nat.sub_sub]
  have sq : ∀ j < N, ∑ k, (h j k)^2 = ((3*N-3 : ℕ) : ℝ) - j := by
    intro j hj
    unfold h
    rw [norm _ (by omega) _ (by omega), ← Nat.cast_add, eq_sub_iff_add_eq, ← Nat.cast_add]
    congr 1
    omega
  have result := hankelBound x y h N (3*N-3) block sq
  simpa [finrank_pi_fintype, finrank_pi] using result

end CountGrid

#print axioms CountGrid.orbitBound
#print axioms CountGrid.hankelBound
#print axioms CountGrid.shiftBound
