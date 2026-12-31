import Mathlib.Algebra.CharZero.Infinite
import Mathlib.Data.Real.Basic
import Mathlib.GroupTheory.CosetCover
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Data.Fintype.Powerset

/- The query maps in the application are z ↦ a zᵀ. The parameter z
   here is unrestricted because the square penalty can be rescaled. -/
namespace OnePrice

variable {A Z M : Type} [Finite A] [AddCommGroup Z] [Module ℝ Z]
    [AddCommGroup M] [Module ℝ M] {L : ℕ}

def readings (D : Fin L → M) (S : Finset (Fin L)) : Submodule ℝ M :=
  Submodule.span ℝ (D '' (S : Set (Fin L)))

/-- One test vector simultaneously witnesses every non-containment.
    The support can be chosen after the test, even adversarially. -/
theorem commonTest (F : A → Z →ₗ[ℝ] M) (D : Fin L → M) :
    ∃ z : Z, ∀ a S, F a z ∈ readings D S → ∀ w, F a w ∈ readings D S := by
  classical
  let U (i : A × Finset (Fin L)) := (readings D i.2).comap (F i.1)
  let Bad := {i // U i ≠ ⊤}
  by_contra! fail
  have covers : ⋃ i : Bad, (U i.val : Set Z) = Set.univ := by
    apply Set.eq_univ_of_forall
    intro z
    obtain ⟨a, S, hz, w, hw⟩ := fail z
    have h : U (a,S) ≠ ⊤ := by
      intro he
      apply hw
      change w ∈ U (a,S)
      rw [he]
      trivial
    exact Set.mem_iUnion.mpr ⟨⟨(a,S), h⟩, hz⟩
  obtain ⟨i, hi⟩ := Subspace.exists_eq_top_of_iUnion_eq_univ
    (p := fun i : Bad => U i.val) covers
  exact i.property hi

/-- At a fixed cap, t lower-bounds the worst common support in every store.
    Failure of a query is allowed in this definition. -/
def Hard (F : A → Z →ₗ[ℝ] M) (L t : ℕ) : Prop :=
  ∀ D : Fin L → M, ∃ a, ∀ S, (∀ z, F a z ∈ readings D S) → t ≤ S.card

/-- R m N means there is a representation on m labels of cost N.
    Under the cap, one dictionary must work for every a and z. For
    each such price the selected readings need only span ONE matrix,
    and one child must save at least their number. -/
def Restricts (F : A → Z →ₗ[ℝ] M) (R : ℕ → ℕ → Prop) (u r : ℕ) : Prop :=
  ∀ m N, R m N → 2*u + r ≤ m → 2*N ≤ u^3 →
    ∃ D : Fin (u^3) → M, ∀ a z, ∃ S N',
      F a z ∈ readings D S ∧ R (m-r) N' ∧ N' + S.card ≤ N

theorem onePath {F : A → Z →ₗ[ℝ] M} {R : ℕ → ℕ → Prop} {u r t : ℕ}
    (hard : Hard F (u^3) t) (step : Restricts F R u r)
    (b m N : ℕ) (start : R m N) (room : 2*u + b*r ≤ m) (cap : 2*N ≤ u^3) :
    ∃ last, R (m-b*r) last ∧ last + b*t ≤ N := by
  induction b generalizing m N with
  | zero => exact ⟨N, by simpa, by simp⟩
  | succ b ih =>
    rw [Nat.succ_mul b r] at room
    obtain ⟨D, price⟩ := step m N start (by omega) cap
    obtain ⟨a, need⟩ := hard D
    obtain ⟨z, test⟩ := commonTest F D
    obtain ⟨S, N', hz, child, save⟩ := price a z
    have paid := need S (test a S hz)
    obtain ⟨last, final, budget⟩ := ih (m-r) N' child (by omega) (by omega)
    refine ⟨last, ?_, ?_⟩
    · rw [Nat.succ_mul b r, Nat.add_comm (b*r), ← Nat.sub_sub]
      exact final
    · rw [Nat.succ_mul b t]
      omega

/-- The split also covers expensive representations without constructing
    even the first dictionary. -/
theorem transfer {F : A → Z →ₗ[ℝ] M} {R : ℕ → ℕ → Prop} {n u b r t N : ℕ}
    (hard : Hard F (u^3) t) (step : Restricts F R u r)
    (start : R n N) (coord : t ≤ u^2)
    (labels : 5*u ≤ n) (small : 2*b ≤ u) (length : 2*(b*r) ≤ n) :
    b*t ≤ N := by
  by_cases cap : 2*N ≤ u^3
  · obtain ⟨_, _, h⟩ := onePath hard step b n N start (by omega) cap
    omega
  · have h := Nat.mul_le_mul small coord
    rw [Nat.mul_assoc, show u * u^2 = u^3 by rw [Nat.mul_comm, ← pow_succ]] at h
    omega

#print axioms commonTest
#print axioms onePath
#print axioms transfer
end OnePrice
