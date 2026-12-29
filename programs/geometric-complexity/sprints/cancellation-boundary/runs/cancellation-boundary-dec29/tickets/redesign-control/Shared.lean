import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
A selector that chooses the same lifted column for all rows must supply
at least 2^k real features if the signed state table is exact.
-/

namespace SharedWitness
open Matrix

abbrev Bits (k : ℕ) := Fin k → Bool

def phase (a b : Bool) : ℝ := if a && b then -1 else 1

def signs (k : ℕ) : Matrix (Bits k) (Bits k) ℝ :=
  Matrix.of fun x s => ∏ i, phase (x i) (s i)

lemma localSum (a b : Bool) :
    ∑ e : Bool, phase a e * phase b e = (if a = b then (2 : ℝ) else 0) := by
  cases a <;> cases b <;> simp [Fintype.sum_bool, phase, one_add_one_eq_two]

theorem gram (k : ℕ) :
    signs k * (signs k)ᵀ = Matrix.diagonal (fun _ : Bits k => (2 : ℝ)^k) := by
  ext x y
  simp only [Matrix.mul_apply, transpose_apply, signs, of_apply, ← Finset.prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ : Fin k => Bool)
    (fun i e => phase (x i) e * phase (y i) e)]
  simp only [localSum]
  by_cases h : x = y
  · subst y
    simp
  · rw [diagonal_apply_ne _ h]
    obtain ⟨i, hi⟩ := Function.ne_iff.mp h
    apply Finset.prod_eq_zero (Finset.mem_univ i)
    simp [hi]

theorem features {k : ℕ} {I : Type} [Fintype I]
    (row : Bits k → I → ℝ) (column : Bits k → I → ℝ)
    (fits : ∀ x s, ∑ i, row x i * column s i = signs k x s) :
    2^k ≤ Fintype.card I := by
  classical
  let A : Matrix (Bits k) I ℝ := Matrix.of row
  let B : Matrix I (Bits k) ℝ := Matrix.of (fun i s => column s i)
  have eqn : A * B = signs k := by
    ext x s
    exact fits x s
  have h := (rank_mul_le_left (signs k) (signs k)ᵀ).trans
    (eqn ▸ (rank_mul_le_left A B).trans (rank_le_card_width A) :
      (signs k).rank ≤ Fintype.card I)
  rw [gram, rank_diagonal] at h
  simpa [Bits, Fintype.card_fun, pow_ne_zero k (two_ne_zero : (2 : ℝ) ≠ 0)] using h

/- One of the f(i)+1 slots can store the constant. The piece and input
   can depend arbitrarily on the column, but must work for every row. -/
theorem sharedCost {k : ℕ} {P : Type} [Fintype P] (f : P → ℕ)
    (piece : Bits k → P)
    (col : ∀ s, Fin (f (piece s) + 1) → ℝ)
    (rule : ∀ _ : Bits k, ∀ p, Fin (f p + 1) → ℝ)
    (fits : ∀ x s, ∑ j, rule x (piece s) j * col s j = signs k x s) :
    2^k ≤ ∑ p, (f p + 1) := by
  classical
  let I := Σ p : P, Fin (f p + 1)
  let A : Bits k → I → ℝ := fun x i => rule x i.1 i.2
  let B : Bits k → I → ℝ := fun s i =>
    if h : i.1 = piece s then col s (h ▸ i.2) else 0
  have ok : ∀ x s, ∑ i, A x i * B s i = signs k x s := by
    intro x s
    rw [Fintype.sum_sigma, Finset.sum_eq_single (piece s)]
    · simpa [A, B] using fits x s
    · intro p _ hp
      simp [B, hp]
    · simp
  simpa [I, Fintype.card_sigma] using features A B ok

/-- An upper bound on an entire nonempty polyhedron forces the linear
    part of an affine readout into the span of the constraint normals. -/
lemma boundedReadout {E : Type} [AddCommGroup E] [Module ℝ E] {n : ℕ}
    (A : Fin n → E →ₗ[ℝ] ℝ) (b : Fin n → ℝ)
    (inhab : ∃ z, ∀ i, A i z ≤ b i)
    (L : E →ₗ[ℝ] ℝ) (c : ℝ)
    (bounded : ∀ z, (∀ i, A i z ≤ b i) → c + L z ≤ 1) :
    ∃ a : Fin n → ℝ, ∀ z, ∑ i, a i * A i z = L z := by
  obtain ⟨z, hz⟩ := inhab
  have hker : (⨅ i, LinearMap.ker (A i)) ≤ LinearMap.ker L := by
    intro v hv
    have zero : ∀ i, A i v = 0 := fun i =>
      LinearMap.mem_ker.mp ((Submodule.mem_iInf _).mp hv i)
    apply LinearMap.mem_ker.mpr
    by_contra hn
    let t := (2 - c - L z) / L v
    have eq : t * L v = 2 - c - L z := div_mul_cancel₀ _ hn
    have h := bounded (z + t • v) (by
      intro i
      simpa [map_add, map_smul, zero] using hz i)
    rw [map_add, map_smul, smul_eq_mul, eq] at h
    linarith
  obtain ⟨a, ha⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp
    (mem_span_of_iInf_ker_le_ker hker)
  refine ⟨a, fun z => ?_⟩
  simpa [LinearMap.coeFn_sum, Finset.sum_apply, LinearMap.smul_apply,
    smul_eq_mul] using LinearMap.congr_fun ha z

/-- Work on affine-hull coordinates of each domain. The selected point
    for each column is shared, and the bounded affine rules vary by row.
    No restriction is placed on the dimension of the lifted coordinate space. -/
theorem polyhedralCost {k : ℕ} {P : Type} [Fintype P] (f : P → ℕ)
    (E : P → Type) [∀ p, AddCommGroup (E p)] [∀ p, Module ℝ (E p)]
    (A : ∀ p, Fin (f p) → E p →ₗ[ℝ] ℝ)
    (b : ∀ p, Fin (f p) → ℝ)
    (inhab : ∀ p, ∃ z, ∀ i, A p i z ≤ b p i)
    (piece : Bits k → P) (point : ∀ s, E (piece s))
    (L : Bits k → ∀ p, E p →ₗ[ℝ] ℝ) (c : Bits k → P → ℝ)
    (bounded : ∀ x p z, (∀ i, A p i z ≤ b p i) → c x p + L x p z ≤ 1)
    (fits : ∀ x s, c x (piece s) + L x (piece s) (point s) = signs k x s) :
    2^k ≤ ∑ p, (f p + 1) := by
  classical
  have coeff := fun x p => boundedReadout (A p) (b p) (inhab p)
    (L x p) (c x p) (bounded x p)
  let a := fun x p => Classical.choose (coeff x p)
  let col : ∀ s, Fin (f (piece s) + 1) → ℝ :=
    fun s => Fin.cons (α := fun _ => ℝ) 1 (fun i => A (piece s) i (point s))
  let rule : Bits k → ∀ p, Fin (f p + 1) → ℝ :=
    fun x p => Fin.cons (α := fun _ => ℝ) (c x p) (a x p)
  apply sharedCost f piece col rule
  intro x s
  rw [Fin.sum_univ_succ]
  simp only [col, rule, Fin.cons_zero, Fin.cons_succ, mul_one]
  rw [← fits x s]
  exact congrArg (fun w => c x (piece s) + w)
    (Classical.choose_spec (coeff x (piece s)) (point s))

#print axioms SharedWitness.boundedReadout
#print axioms SharedWitness.polyhedralCost
#print axioms SharedWitness.gram
#print axioms SharedWitness.features
#print axioms SharedWitness.sharedCost

end SharedWitness
