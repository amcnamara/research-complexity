import Mathlib.LinearAlgebra.LinearIndependent.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Fintype.BigOperators

/-! Finite parts of the selector test and the propagation argument.
No assertion of a polytope model is axiomatized here. -/

namespace ProjectedParity

abbrev K := ZMod 2

/-- A projected simplex with one selected tag per slot has a diagonal
edge matrix. This covers independent choices and one shared pattern. -/
theorem identity_block {I A : Type*} [Fintype I] [DecidableEq I]
    [DecidableEq A] [DecidableEq (I → A)] (row col : I → A) :
    Matrix.det (Matrix.diagonal (fun i => if row i = col i then (1 : ℤ) else 0))
      = if row = col then 1 else 0 := by
  classical
  rw [Matrix.det_diagonal]
  split
  next eq => simp [eq]
  next h =>
    have : ∃ i, row i ≠ col i := by
      by_contra! heq
      exact h (funext heq)
    obtain ⟨i, hi⟩ := this
    exact Finset.prod_eq_zero (Finset.mem_univ i) (if_neg hi)

section Propagation
variable {S I V : Type*} [Fintype I] [AddCommGroup V] [Module K V]

/-- The surviving rays have independent normals v plus one ray with normal
their sum mod 2. This also covers two opposite rays with I a singleton. -/
def rays (v : I → V) : Option I → V
  | none => ∑ i, v i
  | some i => v i

theorem balanced_star (v : I → V) (ind : LinearIndependent K v)
    (w : Option I → K)
    (bal : ∑ i, w i • rays v i = 0) (a b : Option I) : w a = w b := by
  rw [Fintype.sum_option] at bal
  have same : ∀ i, w i = w none := by
    have eq : (∑ i, w (some i) • v i) = ∑ i, w none • v i := by
      change w none • (∑ i, v i) + (∑ i, w (some i) • v i) = 0 at bal
      rw [Finset.smul_sum] at bal
      have htwo (y : V) : y + y = 0 := by
        have h : (2 : K) = 0 := by decide
        rw [← two_smul K y, h, zero_smul]
      exact add_left_cancel (bal.trans (htwo _).symm)
    intro i
    cases i with
    | none => rfl
    | some i =>
      exact ind.eq_coords_of_eq (f := fun j => w (some j)) (g := fun _ => w none) eq i
  exact (same a).trans (same b).symm

/-- Local witnesses allow different numbers of rays and different
ambient quotient spaces at every incidence. Use a fixed ambient V by
embedding each normal space into V when applying this statement. -/
theorem propagate (w : S → K) (adj : S → S → Prop)
    (link : ∀ s t, adj s t → ∃ (d : ℕ) (v : Fin d → V) (f : Option (Fin d) → S)
        (i j : Option (Fin d)), f i = s ∧ f j = t ∧ LinearIndependent K v ∧
            (∑ a, w (f a) • rays v a) = 0)
    (base : S) (reach : ∀ s, Relation.ReflTransGen adj base s) :
    ∀ s, w s = w base := by
  intro s
  induction reach s with
  | refl => rfl
  | @tail x y _ edge ih =>
    obtain ⟨_, v, f, i, j, hi, hj, h, bal⟩ := link x y edge
    have eq : w (f j) = w (f i) := balanced_star v h (w ∘ f) bal j i
    rw [← hj, eq, hi, ih]

/-- All true rows are congruent modulo the span U of spurious rows,
if the remaining stars have the indicated normals and balance equations
after every functional killing U. -/
theorem same_coset {R : Type*} [AddCommGroup R] [Module K R]
    (row : S → R) (adj : S → S → Prop) (U : Subspace K R)
    (link : ∀ L : Module.Dual K R, L ∈ U.dualAnnihilator →
      ∀ s t, adj s t → ∃ (d : ℕ) (v : Fin d → V) (f : Option (Fin d) → S)
        (i j : Option (Fin d)), f i = s ∧ f j = t ∧ LinearIndependent K v ∧
            (∑ a, L (row (f a)) • rays v a) = 0)
    (base : S) (reach : ∀ s, Relation.ReflTransGen adj base s) (s : S) :
    row s - row base ∈ U := by
  apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff U _).mp
  intro L hL
  rw [map_sub, sub_eq_zero]
  exact propagate (V := V) (L ∘ row) adj (link L hL) base reach s

end Propagation

/-- A first gate with nonconstant label after quotienting by spurious
directions could see only two child labels. The edge law is required
between every two target words on opposite sides. -/
theorem two_labels {S V : Type*} [AddCommGroup V]
    (f p : S → V) (a b : V)
    (two : ∀ x, f x = a ∨ f x = b)
    (edge : ∀ x y, f x ≠ f y → f x - f y = p x - p y)
    (rich : ∀ x y, ∃ z, p z ≠ p x ∧ p z ≠ p y) (x y : S) : f x = f y := by
  by_contra h
  obtain ⟨z, hz, hy⟩ := rich x y
  have cover : f z = f x ∨ f z = f y := by
    rcases two x with hx | hx <;> rcases two y with h' | h'
    · exact False.elim (h (hx.trans h'.symm))
    · rcases two z with h1 | h1
      · exact Or.inl (h1.trans hx.symm)
      · exact Or.inr (h1.trans h'.symm)
    · rcases two z with h1 | h1
      · exact Or.inr (h1.trans h'.symm)
      · exact Or.inl (h1.trans hx.symm)
    · exact False.elim (h (hx.trans h'.symm))
  rcases cover with hzx | hzy
  · have eq := edge z y (by rwa [hzx])
    rw [hzx, edge x y h] at eq
    exact hz (sub_left_inj.mp eq.symm)
  · have eq := edge z x (by simpa [hzy] using Ne.symm h)
    rw [hzy, edge y x (Ne.symm h)] at eq
    exact hy (sub_left_inj.mp eq.symm)

/-- Each strict increase gives a row with all earlier slots zero
and its new slot one. No copy is charged at a second price. -/
theorem distinct_pivots {I G : Type*} [LinearOrder I] [Fintype I]
    (row : I → G → K) (gate : I → G)
    (diag : ∀ i, row i (gate i) = 1)
    (tri : ∀ i j, i < j → row j (gate i) = 0) :
    LinearIndependent K row := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro c hc i
  let A := Finset.univ.filter (fun a => c a ≠ 0)
  by_contra h
  have hi : i ∈ A := Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩
  have ne : A.Nonempty := ⟨i, hi⟩
  let m := A.min' ne
  have hm : m ∈ A := A.min'_mem _
  have e := congrFun hc (gate m)
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at e
  rw [Finset.sum_eq_single_of_mem m (Finset.mem_univ _)] at e
  · rw [diag, mul_one] at e
    exact (Finset.mem_filter.mp hm).2 e
  · intro j _ hj
    by_cases h0 : c j = 0
    · rw [h0, zero_mul]
    have hj' : j ∈ A := Finset.mem_filter.mpr ⟨Finset.mem_univ _, h0⟩
    have hlt : m < j := lt_of_le_of_ne (A.min'_le j hj') (Ne.symm hj)
    rw [tri m j hlt, mul_zero]

#print axioms two_labels
#print axioms distinct_pivots

#print axioms identity_block
#print axioms balanced_star
#print axioms propagate
#print axioms same_coset
end ProjectedParity
