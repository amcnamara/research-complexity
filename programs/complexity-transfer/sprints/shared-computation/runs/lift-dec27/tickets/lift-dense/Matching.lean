import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Matrix.ColumnRowPartitioned
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Algebra.Field.ZMod

/-! Recovering a matching from a conserving assignment. The marked
rows and columns are indexed by the first part of each sum type.
The support relation may include extra pairs of even multiplicity. -/
namespace DenseMatching

open Matrix Module
variable {R C M : Type} [Fintype R] [Fintype C] [Fintype M]
variable {K : Type} [Field K]

/-- Choose independent columns, then independent rows on those columns. -/
theorem rankPairs (A : Matrix R C K) :
    ∃ (I : Type) (_ : Fintype I) (a : I → R) (b : I → C),
    Function.Injective a ∧ Function.Injective b ∧ Fintype.card I = A.rank ∧
    ∀ i, A (a i) (b i) ≠ 0 := by
  classical
  obtain ⟨I, b, inj, sub, hi⟩ := exists_linearIndependent' K A.col
  letI := Fintype.ofInjective b inj
  let B := A.submatrix id b
  have hB : B.rank = A.rank := by
    rw [rank_eq_finrank_span_cols, rank_eq_finrank_span_cols, ← sub]
    rfl
  have num := linearIndependent_iff_card_eq_finrank_span.mp hi
  unfold Set.finrank at num
  rw [sub, ← rank_eq_finrank_span_cols] at num
  obtain ⟨J, a, ia, same, hj⟩ := exists_linearIndependent' K B.row
  letI := Fintype.ofInjective a ia
  have num' := linearIndependent_iff_card_eq_finrank_span.mp hj
  unfold Set.finrank at num'
  rw [same, ← rank_eq_finrank_span_row, hB] at num'
  let e := Fintype.equivOfCardEq (num.trans num'.symm)
  let D := B.submatrix (a ∘ e) id
  have indep : LinearIndependent K D.row := hj.comp e e.injective
  have nz : D.det ≠ 0 :=
    isUnit_iff_ne_zero.mp ((isUnit_iff_isUnit_det D).mp (linearIndependent_rows_iff_isUnit.mp indep))
  rw [det_apply] at nz
  obtain ⟨p, _, hp⟩ := Finset.exists_ne_zero_of_sum_ne_zero nz
  refine ⟨I, inferInstance, a ∘ e ∘ p, b, ia.comp (e.injective.comp p.injective), inj, num, ?_⟩
  intro i
  by_contra bad
  have zero : D (p i) i = 0 := bad
  exact hp (by rw [Finset.prod_eq_zero (f := fun j => D (p j) j) (Finset.mem_univ i) zero, smul_zero])

/-- The equations say the marked rows and columns are combinations of
the unmarked ones. Both deletions together leave enough rank. -/
theorem deficit [DecidableEq R] [DecidableEq C]
    (A : Matrix M M K) (B : Matrix M C K) (D : Matrix R M K) (E : Matrix R C K)
    (X : Matrix M R K) (Y : Matrix C M K)
    (top : A = X * D) (right : B = X * E) (bottom : D = E * Y)
    (edge : (M ⊕ R) → (M ⊕ C) → Prop)
    (marks : ∀ i, edge (.inl i) (.inl i))
    (entries : ∀ i j, E i j ≠ 0 → edge (.inr i) (.inr j)) :
    ∃ (I : Type) (_ : Fintype I) (a : I → (M ⊕ R)) (b : I → (M ⊕ C)),
    Function.Injective a ∧ Function.Injective b ∧
    (fromBlocks A B D E).rank + Fintype.card M ≤ Fintype.card I ∧
    ∀ i, edge (a i) (b i) := by
  have factor : fromBlocks A B D E = fromRows X 1 * E * fromCols Y 1 := by
    rw [fromRows_mul, fromRows_mul_fromCols, Matrix.one_mul, Matrix.mul_one, Matrix.mul_one,
      Matrix.mul_assoc, ← bottom, ← top, ← right]
  have le : (fromBlocks A B D E).rank ≤ E.rank := by
    rw [factor]
    exact (rank_mul_le_left _ _).trans (rank_mul_le_right _ _)
  obtain ⟨J, inst, a, b, ia, ib, size, pairs⟩ := rankPairs E
  refine ⟨M ⊕ J, inferInstance, Sum.map id a, Sum.map id b,
    Function.injective_id.sumMap ia, Function.injective_id.sumMap ib, ?_, ?_⟩
  · rw [Fintype.card_sum, size, add_comm]
    exact Nat.add_le_add_left le _
  · rintro (i | j)
    · exact marks i
    · exact entries _ _ (pairs j)

section Forms
variable {P : Type} [AddCommGroup P] [Module K P]

theorem readouts [DecidableEq M] (p : M → P) (ind : LinearIndependent K p) :
    ∃ f : M → P →ₗ[K] K, ∀ i j, f i (p j) = if j = i then 1 else 0 := by
  let B := Basis.span ind
  choose f hf using fun i : M =>
    (B.constr K (fun j => if j = i then (1 : K) else 0)).exists_extend
  refine ⟨f, ?_⟩
  intro i j
  have a := LinearMap.congr_fun (hf i) (B j)
  simpa [B, Basis.span_apply, Basis.constr_basis] using a

omit [Fintype C] in
theorem combine [DecidableEq M] (p : M → P) (q : R → P) (f : M → P →ₗ[K] K)
    (hf : ∀ i j, f i (p j) = if j = i then 1 else 0)
    (U : Matrix M C K) (V : Matrix R C K)
    (eqn : ∀ j, (∑ i, U i j • p i) + (∑ r, V r j • q r) = 0) :
    U = Matrix.of (fun i r => -f i (q r)) * V := by
  ext i j
  have h := congrArg (f i) (eqn j)
  simp [map_sum, hf, mul_ite] at h
  rw [Matrix.mul_apply]
  simpa [Finset.sum_neg_distrib, neg_mul, mul_comm] using eq_neg_of_add_eq_zero_left h

variable {Q : Type} [AddCommGroup Q] [Module K Q]

/-- The p and q vectors are the two sets of marked labels. The p' and q'
vectors give the unmarked labels on the respective sides. -/
theorem marked
    (A : Matrix M M K) (B : Matrix M C K) (D : Matrix R M K) (E : Matrix R C K)
    (p : M → P) (p' : R → P) (q : M → Q) (q' : C → Q)
    (ip : LinearIndependent K p) (iq : LinearIndependent K q)
    (left : ∀ j, (∑ i, A i j • p i) + (∑ r, D r j • p' r) = 0)
    (left' : ∀ j, (∑ i, B i j • p i) + (∑ r, E r j • p' r) = 0)
    (right : ∀ i, (∑ j, D i j • q j) + (∑ c, E i c • q' c) = 0)
    (edge : (M ⊕ R) → (M ⊕ C) → Prop)
    (marks : ∀ i, edge (.inl i) (.inl i))
    (entries : ∀ i j, E i j ≠ 0 → edge (.inr i) (.inr j)) :
    ∃ (I : Type) (_ : Fintype I) (a : I → (M ⊕ R)) (b : I → (M ⊕ C)),
    Function.Injective a ∧ Function.Injective b ∧
    (fromBlocks A B D E).rank + Fintype.card M ≤ Fintype.card I ∧
    ∀ i, edge (a i) (b i) := by
  classical
  obtain ⟨f, hf⟩ := readouts p ip
  obtain ⟨g, hg⟩ := readouts q iq
  have a := combine p p' f hf A D left
  have b := combine p p' f hf B E left'
  have d := congrArg Matrix.transpose (combine q q' g hg Dᵀ Eᵀ right)
  rw [transpose_transpose, transpose_mul, transpose_transpose] at d
  exact deficit A B D E _ _ a b d edge marks entries

end Forms

section Binary
local notation "F" => ZMod 2
variable {X Y : Type}

private theorem hit {a : X → F} (ha : a ≠ 0) : ∃ i, a i = 1 := by
  have binary : ∀ u : F, u ≠ 1 → u = 0 := by decide
  refine Classical.byContradiction ?_
  intro h
  exact ha (funext fun i => binary _ (fun hi => h ⟨i, hi⟩))

/-- Nonzero products summing to zero at a degree-two vertex. -/
theorem pair (p q : X → F) (a b : Y → F) (hp : p ≠ 0) (ha : a ≠ 0)
    (eq : ∀ i j, p i * a j + q i * b j = 0) : p = q ∧ a = b := by
  have bit : ∀ x y : F, 1 * 1 + x * y = 0 → x = 1 ∧ y = 1 := by decide
  have same : ∀ x y : F, x + y = 0 → x = y := by decide
  obtain ⟨i, hi⟩ := hit hp
  obtain ⟨j, hj⟩ := hit ha
  have h := eq i j
  rw [hi, hj] at h
  obtain ⟨u, v⟩ := bit _ _ h
  exact ⟨funext fun k => same _ _ (by simpa [hj,v] using eq k j),
    funext fun k => same _ _ (by simpa [hi,u] using eq i k)⟩

/-- Three nonzero binary products at a conserving vertex have a common
first or common second factor. -/
theorem triple (p q r : X → F) (a b c : Y → F)
    (hp : p ≠ 0) (hq : q ≠ 0) (hr : r ≠ 0)
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (eq : ∀ i j, p i * a j + q i * b j + r i * c j = 0) :
    (p = q ∧ q = r) ∨ (a = b ∧ b = c) := by
  by_cases h : p = q
  · have e : ∀ i j, r i * c j + q i * (a+b) j = 0 := by
      intro i j
      rw [Pi.add_apply, mul_add, add_comm, ← h]
      simpa [h] using eq i j
    exact Or.inl ⟨h, (pair r q c (a+b) hr hc e).1.symm⟩
  obtain ⟨i, hi⟩ : ∃ i, p i ≠ q i := by
    exact Classical.byContradiction fun bad => h (funext fun i =>
      Classical.byContradiction fun hne => bad ⟨i, hne⟩)
  have same : ∀ x y : F, x + y = 0 → x = y := by decide
  right
  rcases (by decide : ∀ x y : F, x ≠ y → (x = 1 ∧ y = 0) ∨ (x = 0 ∧ y = 1)) _ _ hi with e | e
  · have ac : a = c := by
      have v : a = fun j => r i * c j := funext fun j =>
        same _ _ (by simpa [e.1, e.2] using eq i j)
      have one : r i = 1 := Classical.byContradiction fun hn => ha (by
        have z := (by decide : ∀ x : F, x ≠ 1 → x = 0) _ hn
        rw [v, z]; ext; simp)
      simpa [one] using v
    have f : ∀ k j, q k * b j + (p+r) k * c j = 0 := by
      intro k j
      rw [Pi.add_apply, add_mul, ← add_assoc, add_comm (q k * b j)]
      simpa [ac] using eq k j
    have bc := (pair q (p+r) b c hq hb f).2
    exact ⟨ac.trans bc.symm, bc⟩
  · have bc : b = c := by
      have v : b = fun j => r i * c j := funext fun j =>
        same _ _ (by simpa [e.1, e.2] using eq i j)
      have one : r i = 1 := Classical.byContradiction fun hn => hb (by
        have z := (by decide : ∀ x : F, x ≠ 1 → x = 0) _ hn
        rw [v, z]; ext; simp)
      simpa [one] using v
    have f : ∀ k j, p k * a j + (q+r) k * c j = 0 := by
      intro k j
      rw [Pi.add_apply, add_mul, ← add_assoc]
      simpa [bc] using eq k j
    exact ⟨(pair p (q+r) a c hp ha f).2.trans bc.symm, bc⟩
end Binary

#print axioms rankPairs
#print axioms deficit
#print axioms marked
#print axioms pair
#print axioms triple

end DenseMatching
