import Mathlib.LinearAlgebra.FiniteDimensional.Basic

/-!
Join two disjoint sets of varying inputs on the same amplitude. The values
lie in an arbitrary vector space, e.g. functions of all remaining labels
including the output coordinate of a rooted tree. The supplied ranks are
computed on slices before the other input is fixed.
-/

namespace Segments
open Module Set Submodule

variable {X Y V : Type*} [AddCommGroup V]
    [Fintype X] [Fintype Y]

/-- Choose pivots from the actual rows. Each expansion is valid as a
vector identity, hence also on any restriction of the remaining inputs. -/
theorem rows (K : Type*) [Field K] {A B : Type*} [Fintype A]
    [AddCommGroup B] [Module K B] (g : A → B) :
    ∃ a : Fin ((range g).finrank K) → A, ∀ x : A,
      ∃ c : Fin ((range g).finrank K) → K, ∑ i, c i • g (a i) = g x := by
  classical
  letI := Module.Finite.span_of_finite K (Set.finite_range g)
  obtain ⟨u, hu, hs, _⟩ := exists_fun_fin_finrank_span_eq K (range g)
  choose a ha using hu
  refine ⟨a, fun x => ?_⟩
  have hx : g x ∈ span K (range u) := by
    rw [hs]
    exact subset_span (mem_range_self x)
  obtain ⟨c, hc⟩ := (mem_span_range_iff_exists_fun K).mp hx
  exact ⟨c, by simpa only [ha] using hc⟩

theorem join (K : Type*) [Field K] [Module K V] (f : X → Y → V) :
    (range (fun p : X × Y => f p.1 p.2)).finrank K ≤
      (range f).finrank K * (range (fun y x => f x y)).finrank K := by
  classical
  let g : Y → X → V := fun y x => f x y
  obtain ⟨a, ha⟩ := rows K f
  obtain ⟨b, hb⟩ := rows K g
  let piv : Fin ((range f).finrank K) × Fin ((range g).finrank K) → V :=
    fun ij => f (a ij.1) (b ij.2)
  have h : span K (range (fun p : X × Y => f p.1 p.2)) ≤ span K (range piv) := by
    refine span_le.mpr ?_
    rintro _ ⟨⟨x, y⟩, rfl⟩
    obtain ⟨c, hc⟩ := ha x
    obtain ⟨d, hd⟩ := hb y
    apply (mem_span_range_iff_exists_fun K).mpr
    refine ⟨fun ij => c ij.1 * d ij.2, ?_⟩
    rw [Fintype.sum_prod_type]
    simp only [piv, mul_smul, ← Finset.smul_sum]
    have he (u : X) : ∑ j, d j • f u (b j) = f u y := by
      simpa only [g, Finset.sum_apply, Pi.smul_apply] using congrFun hd u
    simp only [he]
    simpa only [Finset.sum_apply, Pi.smul_apply] using congrFun hc y
  letI := Module.Finite.span_of_finite K (Set.finite_range piv)
  refine (Submodule.finrank_mono h).trans ?_
  simpa only [Fintype.card_prod, Fintype.card_fin] using
    (finrank_range_le_card (R := K) piv)

#print axioms rows
#print axioms join
end Segments
