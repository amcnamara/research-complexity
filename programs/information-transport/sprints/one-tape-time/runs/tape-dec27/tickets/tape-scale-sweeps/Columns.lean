import Mathlib.LinearAlgebra.Lagrange
import Mathlib.LinearAlgebra.Vandermonde

/-!
Two facts about the columns emitted by the sweeps. The degree argument needs
only a sample of full cosets. It gives an identity of formal polynomials, so
the same low degree polynomial works on every other coset as well.
-/

namespace SweepColumns

open Polynomial Finset

variable {K : Type*} [Field K]

def moments {v : ℕ} (x y : Fin v → K) (l : Fin v) : K :=
  ∑ i, y i * x i ^ l.val

/-- All moments together preserve the entire block, including off the donor law. -/
theorem block_bijective [Finite K] {v : ℕ} {x : Fin v → K} (hx : Function.Injective x) :
    Function.Bijective (moments x) := by
  apply Finite.injective_iff_bijective.mp
  intro y z he
  apply sub_eq_zero.mp
  apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero hx
  intro l
  simp only [Pi.sub_apply, sub_mul, Finset.sum_sub_distrib]
  exact sub_eq_zero.mpr (congrFun he l)

/-- Any specified groups of uniform rows remain uniform jointly in all columns. -/
theorem groups_bijective [Finite K] {v : ℕ} {G : Type*} [Finite G]
    (x : G → Fin v → K) (hx : ∀ g, Function.Injective (x g)) :
    Function.Bijective (fun y : G → Fin v → K => fun g => moments (x g) (y g)) := by
  apply Finite.injective_iff_bijective.mp
  intro y z he
  funext g
  exact (block_bijective (hx g)).injective (congrFun he g)

variable {I G : Type*} [Fintype I] [Fintype G]

/-- If two polynomials are constant on the same rectangular array of nodes,
and the inner one separates the groups, interpolate the outer one just once. -/
theorem factor_on_groups [Nonempty I] [Nonempty G]
    (x : G × I → K) (u c : G → K) (A p : K[X])
    (hx : Function.Injective x) (hu : Function.Injective u)
    (ha : A.natDegree = Fintype.card I)
    (hp : p.natDegree < Fintype.card G * Fintype.card I)
    (hA : ∀ g i, A.eval (x (g, i)) = u g)
    (hc : ∀ g i, p.eval (x (g, i)) = c g) :
    ∃ q : K[X], q.natDegree < Fintype.card G ∧ p = q.comp A := by
  classical
  let q := Lagrange.interpolate univ u c
  have hq : q.natDegree < Fintype.card G := by
    by_cases hz : q = 0
    · rw [hz, natDegree_zero]
      exact Fintype.card_pos
    rw [natDegree_lt_iff_degree_lt hz]
    simpa only [card_univ] using Lagrange.degree_interpolate_lt c (hu.injOn (s := ↑(univ : Finset G)))
  refine ⟨q, hq, ?_⟩
  apply Polynomial.eq_of_degrees_lt_of_eval_index_eq univ hx.injOn
  · apply lt_of_le_of_lt degree_le_natDegree
    rw [card_univ, Fintype.card_prod]
    exact_mod_cast hp
  · apply lt_of_le_of_lt degree_le_natDegree
    rw [card_univ, Fintype.card_prod, natDegree_comp, ha]
    exact_mod_cast Nat.mul_lt_mul_of_pos_right hq (Fintype.card_pos (α := I))
  · rintro ⟨g, i⟩ _
    rw [hc, eval_comp, hA]
    exact (Lagrange.eval_interpolate_at_node c hu.injOn (mem_univ g)).symm

noncomputable def column (w : I → K) (P : K[X]) (l : ℕ) : K[X] :=
  ∑ i, (P * X ^ l).comp (X + C (w i))

theorem column_eval (w : I → K) (P : K[X]) (l : ℕ) (y : K) :
    (column w P l).eval y = ∑ i, P.eval (y + w i) * (y + w i) ^ l := by
  simp only [column, eval_finset_sum, eval_comp, eval_add, eval_X, eval_C, eval_mul, eval_pow]

/-- The translates permute the summands. The hypotheses on A are supplied
by the annihilator of the additive subgroup enumerated by w. -/
theorem column_degree [Nonempty I] [Nonempty G]
    (w : I → K) (y : G → K) (A P : K[X]) (l : ℕ)
    (hx : Function.Injective (fun z : G × I => y z.1 + w z.2))
    (hu : Function.Injective (fun g => A.eval (y g)))
    (ha : A.natDegree = Fintype.card I)
    (hA : ∀ g i, A.eval (y g + w i) = A.eval (y g))
    (ht : ∀ i, ∃ e : Equiv.Perm I, ∀ j, w i + w j = w (e j))
    (hp : P.natDegree + l < Fintype.card G * Fintype.card I) :
    ∃ q : K[X], q.natDegree < Fintype.card G ∧ column w P l = q.comp A := by
  apply factor_on_groups _ _ (fun g => (column w P l).eval (y g)) _ _ hx hu ha _ hA
  · intro g i
    obtain ⟨e, he⟩ := ht i
    simp only [column_eval]
    apply Fintype.sum_equiv e
    intro j
    rw [add_assoc, he]
  · apply lt_of_le_of_lt _ hp
    apply natDegree_sum_le_of_forall_le
    intro i _
    rw [natDegree_comp, natDegree_X_add_C, mul_one]
    simpa only [natDegree_X_pow] using (natDegree_mul_le (p := P) (q := X ^ l))

#print axioms block_bijective
#print axioms groups_bijective
#print axioms factor_on_groups
#print axioms column_degree

end SweepColumns
