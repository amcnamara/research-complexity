import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Filter Topology

namespace CanonicalCompression

/-- Maximal evaluation. The rank bound is stated directly as the
    absence of n+1 independent images on every line through A. -/
theorem kernel_image {U V : Type*} [AddCommGroup U] [Module ℝ U]
    [NormedAddCommGroup V] [NormedSpace ℝ V] {n : ℕ} (A B : U →ₗ[ℝ] V)
    (z : Fin n → U) (ind : LinearIndependent ℝ (fun i => A (z i)))
    (bound : ∀ t : ℝ, ∀ y : Fin (n+1) → U,
        ¬ LinearIndependent ℝ (fun i => A (y i) + t • B (y i)))
    (x : U) (hx : A x = 0) :
    B x ∈ Submodule.span ℝ (Set.range (fun i => A (z i))) := by
  by_contra h
  let f : ℝ → Fin (n+1) → V :=
    fun t => Fin.cons (B x) (fun i => A (z i) + t • B (z i))
  have hf : LinearIndependent ℝ (f 0) := by
    simpa [f] using ind.fin_cons h
  have hc : Continuous f := by
    apply continuous_pi
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simp [f, continuous_const]
    · simp only [f, Fin.cons_succ]
      exact continuous_const.add (continuous_id.smul continuous_const)
  have near : ∀ᶠ t in 𝓝[≠] (0 : ℝ), LinearIndependent ℝ (f t) :=
    (hc.continuousAt.tendsto.mono_left nhdsWithin_le_nhds).eventually hf.eventually
  have nz : ∀ᶠ t in 𝓝[≠] (0 : ℝ), t ≠ 0 := self_mem_nhdsWithin
  obtain ⟨t, ht', hi⟩ := (nz.and near).exists
  let y : Fin (n+1) → U := Fin.cons (t⁻¹ • x) z
  apply bound t y
  have heq : (fun i => A (y i) + t • B (y i)) = f t := by
    ext i
    refine Fin.cases ?_ (fun j => ?_) i
    · simp [f,y,hx,smul_smul,ht']
    · simp [f,y]
  rwa [heq]

/-- Two maximal evaluations and the rectangular dimension estimate
    bound the dimension remaining after their simultaneous kernels. -/
theorem drop (b d d' r s : ℝ) (hb : 0 ≤ b)
    (hr : r ≤ d-d') (hs : s ≤ d-d') (hd : d' ≤ b*(r+s)) :
    (2*b+1)*d' ≤ 2*b*d := by
  linarith [mul_le_mul_of_nonneg_left hr hb, mul_le_mul_of_nonneg_left hs hb]

/-- An arbitrary bounded signed product can be paid from its own
    mismatch rectangle, including at either endpoint of the bound. -/
theorem absorb (a b e u v : ℝ) (he : 0 ≤ e) (hu : |u| ≤ a) (hv : |v| ≤ b)
    (hb : e*a*b ≤ 1) :
    0 ≤ 1-e*a*b ∧ 0 ≤ a+u ∧ 0 ≤ a-u ∧ 0 ≤ b+v ∧ 0 ≤ b-v ∧
    1-e*u*v = 1-e*a*b + e/2*((a+u)*(b-v)+(a-u)*(b+v)) ∧
    0 ≤ e/2 := by
  rcases abs_le.mp hu with ⟨u1,u2⟩
  rcases abs_le.mp hv with ⟨v1,v2⟩
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by ring, by linarith⟩

#print axioms kernel_image
#print axioms drop
#print axioms absorb
end CanonicalCompression
